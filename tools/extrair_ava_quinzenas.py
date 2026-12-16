"""Extração de disciplinas do AVA UNIVESP organizadas em quinzenas (ex.: COM170).

Complementa ``tools/extrair_ava.py`` (layout em semanas, ex.: DPA005) sem alterar o seu
comportamento. Cada quinzena do Moodle é composta por páginas de introdução e por até
sete módulos em subseções; o conteúdo didático real fica em arquivos Portable Document
Format (PDF), em páginas HTML hospedadas em ``assets.univesp.br`` e em atividades SCORM.

**Exemplo:**

.. code-block:: bash

    uv run tools/extrair_ava.py --modo completo --curso COM170 --saida "<pasta-de-staging>"

.. note::
   Por segurança, atividades ``scorm``, ``quiz`` e ``workshop`` são lidas somente pela página
   informativa (``view.php``). Nunca se abre ``player.php`` nem se inicia tentativa.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlparse

from bs4 import BeautifulSoup, Tag
import httpx

if "extrair_ava" not in sys.modules and __name__ != "extrair_ava_quinzenas_isolado":
    # Quando carregado a partir de ``extrair_ava.py`` executado como script, reaproveita
    # o módulo ``__main__`` em vez de importar o mesmo arquivo uma segunda vez.
    _principal = sys.modules.get("__main__")
    if _principal is not None and hasattr(_principal, "ExtratorDisciplinaAva"):
        sys.modules["extrair_ava"] = _principal

from extrair_ava import (  # noqa: E402
    CursoMoodle,
    ExtratorDisciplinaAva,
    ModuloCurso,
    SecaoCurso,
    escapar_celula_tabela,
    gerar_slug_arquivo,
    limpar_texto_markdown,
    normalizar_url_youtube,
    sanitizar_html_para_markdown,
)

PADRAO_QUINZENA = re.compile(r"^Quinzena\s+(\d{1,2})\b", re.IGNORECASE)
PADRAO_MODULO = re.compile(r"^(?:Q(\d{1,2})\s+)?M[óo]dulo\s+(\d{1,2})\b", re.IGNORECASE)
PADRAO_SECAO_EXTRA = re.compile(r"^Q(\d{1,2})\s+(?!M[óo]dulo)(.+)$", re.IGNORECASE)
PADRAO_APOSTILA = re.compile(r"apostila_quinzena(\d{1,2})_M(\d{1,2})", re.IGNORECASE)
PADRAO_APOSTILA_ALTERNATIVO = re.compile(r"Q(\d{1,2})[-_ ]?M(\d{1,2})", re.IGNORECASE)
EXTENSOES_ANEXO = (".pdf", ".docx", ".xlsx", ".pptx")
TIPOS_SOMENTE_LEITURA = {"scorm", "quiz", "workshop", "assign", "feedback", "lti"}
LIMITE_MINIMO_TEXTO_PDF = 500

# Siglas conhecidas do domínio da disciplina e a sua expansão por extenso.
# Usadas para compor a legenda de siglas exigida pelas regras do repositório.
SIGLAS_CONHECIDAS: dict[str, str] = {
    "AVA": "Ambiente Virtual de Aprendizagem",
    "UNIVESP": "Universidade Virtual do Estado de São Paulo",
    "PDF": "Portable Document Format",
    "IA": "Inteligência Artificial",
    "IAG": "Inteligência Artificial Generativa",
    "LLM": "Large Language Model (modelo de linguagem de grande porte)",
    "RLHF": "Reinforcement Learning from Human Feedback (aprendizado por reforço com feedback humano)",
    "TDAH": "Transtorno de Déficit de Atenção com Hiperatividade",
    "LGPD": "Lei Geral de Proteção de Dados Pessoais",
    "ABNT": "Associação Brasileira de Normas Técnicas",
    "DOI": "Digital Object Identifier (identificador digital de objeto)",
    "UNESCO": "Organização das Nações Unidas para a Educação, a Ciência e a Cultura",
    "USP": "Universidade de São Paulo",
    "TIC": "Tecnologias de Informação e Comunicação",
    "GPT": "Generative Pre-trained Transformer (transformador generativo pré-treinado)",
    "PPC": "Projeto Pedagógico do Curso",
    "FAQ": "Frequently Asked Questions (perguntas frequentes)",
    "EAD": "Educação a Distância",
    "MP4": "formato de vídeo MPEG-4 Part 14",
    "SCORM": "Sharable Content Object Reference Model (modelo de objeto de conteúdo compartilhável)",
    "ONU": "Organização das Nações Unidas",
    "OCDE": "Organização para a Cooperação e Desenvolvimento Econômico",
    "API": "Application Programming Interface (interface de programação de aplicações)",
    "SciELO": "Scientific Electronic Library Online",
}


@dataclass(slots=True)
class QuinzenaMapeada:
    """Agrupa os módulos do Moodle que pertencem a uma mesma quinzena.

    **Exemplo:**

    .. code-block:: python

        quinzena = QuinzenaMapeada(numero=5)
        quinzena.modulos_por_numero.setdefault(1, []).append(modulo)
    """

    numero: int
    titulo: str = ""
    url: str | None = None
    modulos_topo: list[ModuloCurso] = field(default_factory=list)
    modulos_por_numero: dict[int, list[ModuloCurso]] = field(default_factory=dict)
    modulos_extras: list[tuple[str, list[ModuloCurso]]] = field(default_factory=list)


def eh_curso_em_quinzenas(curso: CursoMoodle) -> bool:
    """Indica se o curso possui seções do tipo ``Quinzena N``.

    **Exemplo:**

    .. code-block:: python

        assert eh_curso_em_quinzenas(curso_com170) is True
    """
    return any(PADRAO_QUINZENA.match(secao.titulo) for secao in curso.secoes)


def mapear_quinzenas(secoes: list[SecaoCurso]) -> dict[int, QuinzenaMapeada]:
    """Relaciona seções ``Quinzena N``, ``Qn Módulo k`` e ``Qn <extra>`` por número de quinzena.

    No Moodle da COM170 os módulos da Quinzena 1 aparecem sem prefixo (``Módulo 1``); por
    isso, módulos sem prefixo são atribuídos à Quinzena 1.

    **Exemplo:**

    .. code-block:: python

        mapa = mapear_quinzenas(curso.secoes)
        assert 8 in mapa
    """
    mapa: dict[int, QuinzenaMapeada] = {}

    def obter(numero: int) -> QuinzenaMapeada:
        return mapa.setdefault(numero, QuinzenaMapeada(numero=numero))

    for secao in secoes:
        titulo = secao.titulo.strip()
        correspondencia_quinzena = PADRAO_QUINZENA.match(titulo)
        if correspondencia_quinzena:
            quinzena = obter(int(correspondencia_quinzena.group(1)))
            quinzena.titulo = titulo
            quinzena.url = secao.url
            quinzena.modulos_topo = [m for m in secao.modulos if m.tipo != "subsection"]
            continue

        correspondencia_modulo = PADRAO_MODULO.match(titulo)
        if correspondencia_modulo:
            numero_quinzena = int(correspondencia_modulo.group(1) or 1)
            numero_modulo = int(correspondencia_modulo.group(2))
            obter(numero_quinzena).modulos_por_numero[numero_modulo] = list(secao.modulos)
            continue

        correspondencia_extra = PADRAO_SECAO_EXTRA.match(titulo)
        if correspondencia_extra:
            obter(int(correspondencia_extra.group(1))).modulos_extras.append(
                (titulo, list(secao.modulos))
            )
    return mapa


def montar_legenda_siglas(texto: str) -> str:
    """Gera linha de legenda para siglas conhecidas que não têm expansão imediata no texto.

    Considera expandida a sigla cuja primeira ocorrência vem entre parênteses logo após
    o termo por extenso (ex.: ``Inteligência Artificial (IA)``).

    **Exemplo:**

    .. code-block:: python

        legenda = montar_legenda_siglas("O AVA é usado.")
        assert "AVA" in legenda
    """
    itens: list[str] = []
    for sigla, expansao in SIGLAS_CONHECIDAS.items():
        correspondencia = re.search(rf"(?<![\w]){re.escape(sigla)}(?![\w])", texto)
        if not correspondencia:
            continue
        inicio = correspondencia.start()
        antes = texto[max(0, inicio - 120) : inicio]
        if antes.endswith("(") and expansao.split(" (")[0].lower() in antes.lower():
            continue
        itens.append(f"**{sigla}** — {expansao}")
    if not itens:
        return ""
    return "> **Siglas usadas neste documento:** " + "; ".join(itens) + "."


def limpar_paginas_pdf(paginas: list[str]) -> str:
    """Converte páginas em Markdown bruto (``pymupdf4llm``) em texto contínuo e limpo.

    Remove cabeçalhos e rodapés repetidos, números de página, capas sem conteúdo e
    marcadores de texto de figura, preservando o texto das figuras em citações.

    **Exemplo:**

    .. code-block:: python

        limpo = limpar_paginas_pdf(["## **Título**\\n\\nTexto", "**2**\\n\\nMais texto"])
        assert "Texto" in limpo
    """

    def converter_figura(correspondencia: re.Match[str]) -> str:
        linhas = [
            re.sub(r"<[^>]+>", "", trecho).strip()
            for trecho in re.split(r"<br\s*/?>", correspondencia.group(1))
        ]
        linhas = [linha for linha in linhas if linha]
        if not linhas:
            return ""
        corpo = "\n".join(f"> {linha}" for linha in linhas)
        return f"\n> *[Texto extraído da figura]*\n{corpo}\n"

    padrao_figura = re.compile(
        r"<!--\s*Start of picture text\s*-->(.*?)<!--\s*End of picture text\s*-->", re.DOTALL
    )
    padrao_cabecalho = re.compile(r"^\W*QUINZENA\s+\d+\s*\|", re.IGNORECASE)
    padrao_numero = re.compile(r"^[\W_]*\d{1,3}[\W_]*$")

    def chave(linha: str) -> str:
        return re.sub(r"\s+", " ", re.sub(r"[*#_|>`]", " ", linha)).strip().lower()

    paginas_limpas = [
        re.sub(r"<br\s*/?>", " ", padrao_figura.sub(converter_figura, pagina)) for pagina in paginas
    ]

    contagem: dict[str, int] = {}
    for pagina in paginas_limpas:
        for linha_chave in {chave(l) for l in pagina.split("\n") if 3 <= len(chave(l)) <= 200}:
            contagem[linha_chave] = contagem.get(linha_chave, 0) + 1
    minimo_repeticoes = max(3, int(len(paginas_limpas) * 0.35))
    repetidas = {k for k, v in contagem.items() if v >= minimo_repeticoes and re.search(r"[a-zà-ú]", k)}

    resultado_paginas: list[str] = []
    for pagina in paginas_limpas:
        linhas_mantidas: list[str] = []
        for linha in pagina.split("\n"):
            texto_linha = linha.strip()
            if texto_linha and (
                padrao_cabecalho.match(texto_linha)
                or padrao_numero.match(texto_linha)
                or chave(texto_linha) in repetidas
            ):
                continue
            linhas_mantidas.append(linha.rstrip())
        resultado_paginas.append("\n".join(linhas_mantidas).strip())

    # Descarta capas: páginas iniciais com muito pouco texto corrido.
    while resultado_paginas and len(re.findall(r"[A-Za-zÀ-ú]", resultado_paginas[0])) < 250:
        resultado_paginas.pop(0)

    def pagina_termina_no_meio_da_frase(pagina: str) -> bool:
        ultima = pagina.rstrip().split("\n")[-1].strip()
        if not ultima or ultima.startswith(("#", ">", "|", "-", "*", "![")):
            return False
        return re.search(r"[.!?:;)\]”\"'…]\s*$", ultima) is None

    def pagina_continua_frase(pagina: str) -> bool:
        primeira = pagina.lstrip().split("\n")[0]
        return bool(re.match(r"[a-zà-ú]", primeira))

    paginas_unidas: list[str] = []
    for pagina in (p for p in resultado_paginas if p):
        if (
            paginas_unidas
            and pagina_termina_no_meio_da_frase(paginas_unidas[-1])
            and pagina_continua_frase(pagina)
        ):
            paginas_unidas[-1] = paginas_unidas[-1].rstrip() + " " + pagina.lstrip()
        else:
            paginas_unidas.append(pagina)

    texto = "\n\n".join(paginas_unidas)
    # Remove negrito dentro de títulos e rebaixa os títulos para começarem em H2.
    linhas_finais: list[str] = []
    for linha in texto.split("\n"):
        correspondencia_titulo = re.match(r"^(#{1,6})\s+(.*)$", linha)
        if correspondencia_titulo:
            nivel = min(6, max(2, len(correspondencia_titulo.group(1)) + 0))
            conteudo_titulo = re.sub(r"\*{2}|_{2}", "", correspondencia_titulo.group(2)).strip()
            if not conteudo_titulo:
                continue
            linha = f"{'#' * nivel} {conteudo_titulo}"
        linhas_finais.append(linha)
    texto = "\n".join(linhas_finais)
    texto = re.sub(r"[ \t]+\n", "\n", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    return texto.strip() + "\n"


LIMITE_MARCAS_TEXTO_SOBREPOSTO = 10


def texto_pdf_suspeito(texto: str) -> bool:
    """Detecta texto corrompido por camadas sobrepostas (slides animados, formulários).

    Nesses PDFs o extrator devolve letras repetidas e trechos riscados (``~~``); publicar
    esse texto seria pior do que manter apenas o arquivo original.

    **Exemplo:**

    .. code-block:: python

        assert texto_pdf_suspeito("A ~~t~~ ~~i~~ ~~v~~ " * 5) is True
    """
    return texto.count("~~") >= LIMITE_MARCAS_TEXTO_SOBREPOSTO


def converter_pdf_para_markdown(caminho_pdf: Path) -> tuple[str, int] | None:
    """Converte um PDF com camada de texto em Markdown limpo.

    Retorna ``None`` quando o PDF não tem texto aproveitável (e-books só com imagens) ou quando
    o texto sai corrompido por camadas sobrepostas (ver ``texto_pdf_suspeito``).

    **Exemplo:**

    .. code-block:: python

        resultado = converter_pdf_para_markdown(Path("apostila.pdf"))
    """
    try:
        import pymupdf  # noqa: PLC0415
        import pymupdf4llm  # noqa: PLC0415
    except ImportError as erro:  # pragma: no cover - depende do ambiente
        raise RuntimeError(
            "Dependência 'pymupdf4llm' ausente. Execute via `uv run tools/extrair_ava.py`."
        ) from erro

    documento = pymupdf.open(caminho_pdf)
    try:
        total_texto = sum(len(pagina.get_text()) for pagina in documento)
        if total_texto < LIMITE_MINIMO_TEXTO_PDF:
            return None
        quantidade_paginas = len(documento)
        blocos = pymupdf4llm.to_markdown(documento, page_chunks=True, show_progress=False)
    finally:
        documento.close()
    paginas = [bloco["text"] if isinstance(bloco, dict) else str(bloco) for bloco in blocos]
    texto = limpar_paginas_pdf(paginas)
    if texto_pdf_suspeito(texto):
        return None
    return texto, quantidade_paginas


def montar_bloco_videoaula(raiz: Tag, url_pagina: str, soup: BeautifulSoup) -> Tag | None:
    """Converte o HTML hospedado de uma videoaula em bloco com links explícitos.

    O player incorporado carrega a versão com Libras; o botão "Vídeo sem libras" aponta
    para a versão sem janela de Libras. Também recolhe slides de apoio, link de download
    e legenda.

    **Exemplo:**

    .. code-block:: python

        bloco = montar_bloco_videoaula(raiz, url, soup)
    """
    quadro_youtube = raiz.select_one("iframe[src*='youtube'], iframe[src*='youtu.be']")
    if quadro_youtube is None:
        return None

    titulo_h = raiz.select_one("h1, h2, .text-block-title")
    titulo = re.sub(r"\s+", " ", titulo_h.get_text(" ", strip=True)) if titulo_h else ""

    ancora_sem_libras = raiz.select_one("a.video-download-btn-play")
    ancora_download: Tag | None = None
    ancoras_slides: list[Tag] = []
    for ancora_candidata in raiz.find_all("a", href=True):
        if ancora_candidata is ancora_sem_libras:
            continue
        destino_candidato = ancora_candidata["href"].lower()
        if urlparse(destino_candidato).path.endswith(".pdf"):
            ancoras_slides.append(ancora_candidata)
        elif "download.php" in destino_candidato or ".mp4" in destino_candidato:
            ancora_download = ancora_download or ancora_candidata
    legenda = raiz.select_one(".video-caption")

    url_incorporada = normalizar_url_youtube(urljoin(url_pagina, quadro_youtube["src"].strip()))
    possui_variacao = ancora_sem_libras is not None

    bloco = soup.new_tag("div")
    if titulo:
        paragrafo_titulo = soup.new_tag("p")
        negrito = soup.new_tag("strong")
        negrito.string = titulo
        paragrafo_titulo.append(negrito)
        bloco.append(paragrafo_titulo)

    def adicionar_link(rotulo: str, url: str) -> None:
        paragrafo = soup.new_tag("p")
        ancora = soup.new_tag("a", href=url)
        ancora.string = rotulo
        paragrafo.append(ancora)
        bloco.append(paragrafo)

    adicionar_link(
        "▶ Assistir no YouTube (versão com Libras)" if possui_variacao else "▶ Assistir no YouTube",
        url_incorporada,
    )
    if ancora_sem_libras is not None:
        adicionar_link(
            "▶ Assistir no YouTube (versão sem Libras)",
            normalizar_url_youtube(urljoin(url_pagina, ancora_sem_libras["href"].strip())),
        )
    for ancora_slide in ancoras_slides:
        adicionar_link(
            "Slides de apoio (PDF)",
            urljoin(url_pagina, ancora_slide["href"].strip()),
        )
    if ancora_download is not None:
        adicionar_link(
            "Download do vídeo (MP4)",
            urljoin(url_pagina, ancora_download["href"].strip()),
        )
    if legenda is not None and legenda.get_text(strip=True):
        paragrafo_legenda = soup.new_tag("p")
        paragrafo_legenda.string = re.sub(r"\s+", " ", legenda.get_text(" ", strip=True))
        bloco.append(paragrafo_legenda)
    return bloco


ELEMENTOS_BLOCO = ("p", "div", "ul", "ol", "li", "h1", "h2", "h3", "h4", "h5", "h6", "table", "blockquote", "pre", "section", "article", "dl", "details", "iframe")
CONTENTORES_GENERICOS = ("div", "section", "article", "header", "footer", "main", "figure", "figcaption")


def converter_blocos_em_paragrafos(raiz: Tag) -> None:
    """Transforma contêineres genéricos sem filhos de bloco em parágrafos.

    O conversor Markdown descarta ``div``/``section`` sem inserir quebra de linha, o que cola
    o título ao parágrafo seguinte. Processa do mais interno para o mais externo.

    **Exemplo:**

    .. code-block:: python

        converter_blocos_em_paragrafos(raiz)
    """
    for elemento in reversed(list(raiz.find_all(CONTENTORES_GENERICOS))):
        if elemento.find(ELEMENTOS_BLOCO) is None and elemento.get_text(strip=True):
            elemento.name = "p"


def preparar_html_hospedado(raiz: Tag) -> Tag:
    """Remove elementos decorativos (calendários em grade, legendas visuais) de HTML hospedado.

    **Exemplo:**

    .. code-block:: python

        limpo = preparar_html_hospedado(raiz)
    """
    for lixo in raiz.select("style, script, svg, noscript, table.cal, .cal-mes, .cal-chave, ul.legenda"):
        lixo.decompose()
    # Termos de lista de datas vêm em vários <span> colados ("27 de outubro" + "terça").
    for termo in raiz.find_all("dt"):
        for filho in [f for f in termo.children if isinstance(f, Tag)]:
            anterior = filho.previous_sibling
            if anterior is not None and str(anterior).strip():
                filho.insert_before(" — ")
    # Usa o corpo inteiro: o título e o período da quinzena ficam no <header>, fora do <main>.
    return raiz.body or raiz


class ExtratorQuinzenasAva(ExtratorDisciplinaAva):
    """Extrai uma disciplina em quinzenas para Markdown, PDFs e texto de apostilas.

    Estrutura gerada em ``diretorio_saida``::

        geral/                         # apresentação, guia, FAQ, avisos...
        quinzena-NN/
            ava_introducao.md          # instruções, introdução, datas e orientações
            ava_m1.md ... ava_m7.md    # um arquivo por módulo, com todos os itens
            ava_revisao.md             # apenas quando há seção extra (ex.: Q8)
            material_base_qN_mK.md     # texto da apostila acessível (quando existir)
            anexos/                    # PDFs e modelos baixados
            anexos_md/                 # texto de outros PDFs com camada de texto
        INDICE_EXTRACAO.md

    **Exemplo:**

    .. code-block:: python

        extrator = ExtratorQuinzenasAva(cliente, curso, configuracao)
        resultado = extrator.executar()
    """

    def __init__(
        self,
        cliente: object,
        curso: CursoMoodle,
        configuracao: object,
    ) -> None:
        super().__init__(cliente, curso, configuracao)  # type: ignore[arg-type]
        self.quinzenas = mapear_quinzenas(curso.secoes)
        self._documentos_gerados: list[tuple[int | None, str, Path]] = []
        self._anexos_baixados_cache: dict[str, Path] = {}

    # ------------------------------------------------------------------ execução
    def executar(self):  # type: ignore[override]
        """Executa a extração das quinzenas selecionadas e da seção geral."""
        self.configuracao.diretorio_saida.mkdir(parents=True, exist_ok=True)

        if self.configuracao.modo in ("piloto", "completo"):
            secao_geral = next(
                (s for s in self.curso.secoes if s.numero == 0 or gerar_slug_arquivo(s.titulo).startswith("com170")),
                None,
            )
            if secao_geral is not None:
                self._extrair_geral_quinzenas(secao_geral)

        for numero in sorted(self.quinzenas):
            if self.configuracao.modo != "completo" and numero not in self.configuracao.semanas_selecionadas:
                continue
            self._extrair_quinzena(self.quinzenas[numero])

        self._gerar_indice()
        return self.resultado

    def _diretorio_quinzena(self, numero: int) -> Path:
        return self.configuracao.diretorio_saida / f"quinzena-{numero:02d}"

    # ------------------------------------------------------------------ geral
    def _extrair_geral_quinzenas(self, secao: SecaoCurso) -> None:
        diretorio_geral = self._diretorio_geral()
        for modulo in secao.modulos:
            if not modulo.url or modulo.tipo == "subsection":
                continue
            destino = diretorio_geral / f"{gerar_slug_arquivo(modulo.nome)}.md"
            if modulo.tipo == "forum" and gerar_slug_arquivo(modulo.nome) == "avisos":
                conteudo = self._renderizar_forum_avisos(modulo)
            else:
                conteudo = self._renderizar_item(modulo, diretorio_geral, titulo_nivel=1)
            self._gravar_markdown(destino, self._finalizar_documento(conteudo))
            self._documentos_gerados.append((None, modulo.nome, destino))

    # ------------------------------------------------------------------ quinzena
    def _extrair_quinzena(self, quinzena: QuinzenaMapeada) -> None:
        diretorio = self._diretorio_quinzena(quinzena.numero)
        cabecalho_base = (
            f"> **Disciplina:** {re.sub(r'\s+', ' ', self.curso.nome_completo)} | **Extraído em:** {self.data_extracao}\n"
        )

        if quinzena.modulos_topo:
            partes = [f"# Quinzena {quinzena.numero:02d} — Introdução e Orientações", "", cabecalho_base]
            for modulo in quinzena.modulos_topo:
                partes.append(self._renderizar_item(modulo, diretorio, titulo_nivel=2))
            destino = diretorio / "ava_introducao.md"
            self._gravar_markdown(destino, self._finalizar_documento("\n".join(partes)))
            self._documentos_gerados.append((quinzena.numero, "Introdução e orientações", destino))

        for numero_modulo in sorted(quinzena.modulos_por_numero):
            partes = [
                f"# Quinzena {quinzena.numero:02d} — Módulo {numero_modulo}",
                "",
                cabecalho_base,
            ]
            for modulo in quinzena.modulos_por_numero[numero_modulo]:
                partes.append(
                    self._renderizar_item(
                        modulo,
                        diretorio,
                        titulo_nivel=2,
                        quinzena=quinzena.numero,
                        modulo_numero=numero_modulo,
                    )
                )
            destino = diretorio / f"ava_m{numero_modulo}.md"
            self._gravar_markdown(destino, self._finalizar_documento("\n".join(partes)))
            self._documentos_gerados.append((quinzena.numero, f"Módulo {numero_modulo}", destino))

        for titulo_extra, modulos_extra in quinzena.modulos_extras:
            partes = [f"# Quinzena {quinzena.numero:02d} — {re.sub(r'^Q\d+\s+', '', titulo_extra)}", "", cabecalho_base]
            for modulo in modulos_extra:
                partes.append(
                    self._renderizar_item(
                        modulo, diretorio, titulo_nivel=2, quinzena=quinzena.numero, modulo_numero=1
                    )
                )
            destino = diretorio / "ava_revisao.md"
            self._gravar_markdown(destino, self._finalizar_documento("\n".join(partes)))
            self._documentos_gerados.append((quinzena.numero, titulo_extra, destino))

    # ------------------------------------------------------------------ itens
    def _renderizar_item(
        self,
        modulo: ModuloCurso,
        diretorio_quinzena: Path,
        titulo_nivel: int,
        quinzena: int | None = None,
        modulo_numero: int | None = None,
    ) -> str:
        """Renderiza um módulo do Moodle (qualquer tipo) como seção Markdown."""
        marcador = "#" * titulo_nivel
        linhas = [f"{marcador} {modulo.nome}", ""]
        if not modulo.url:
            linhas.append("_Item sem página própria no AVA._")
            return "\n".join(linhas) + "\n"

        linhas.append(
            f"> **Origem:** [Abrir no Ambiente Virtual de Aprendizagem (AVA)]({modulo.url}) | **Tipo de recurso:** `{modulo.tipo}`"
        )
        linhas.append("")

        try:
            if modulo.tipo == "page":
                corpo, anexos = self._corpo_pagina(modulo, diretorio_quinzena, quinzena, modulo_numero)
            elif modulo.tipo == "url":
                corpo, anexos = self._corpo_url(modulo, diretorio_quinzena, quinzena, modulo_numero)
            elif modulo.tipo == "forum":
                corpo, anexos = self._corpo_forum(modulo), []
            elif modulo.tipo in TIPOS_SOMENTE_LEITURA:
                corpo, anexos = self._corpo_atividade(modulo), []
            else:
                corpo, anexos = self._corpo_pagina(modulo, diretorio_quinzena, quinzena, modulo_numero)
        except httpx.HTTPError as erro_http:
            self.resultado.avisos_execucao.append(f"Falha ao ler '{modulo.nome}': {erro_http}")
            corpo, anexos = f"_Página indisponível no momento da extração ({erro_http})._", []

        linhas.append(self._rebaixar_titulos(corpo, titulo_nivel))
        if anexos:
            linhas.extend(["", "**Anexos oficiais:**", "", "| Material | Arquivo local | Texto extraído | Fonte |", "| :--- | :--- | :--- | :--- |"])
            for rotulo, caminho_local, url_original, caminho_md in anexos:
                relativo = caminho_local.relative_to(self.configuracao.diretorio_saida).as_posix()
                texto_md = (
                    f"[{caminho_md.name}]({caminho_md.relative_to(self.configuracao.diretorio_saida).as_posix()})"
                    if caminho_md
                    else "—"
                )
                linhas.append(
                    f"| {escapar_celula_tabela(rotulo)} | [{caminho_local.name}]({relativo}) | {texto_md} | [Acessar fonte]({url_original}) |"
                )
        return "\n".join(linhas).rstrip() + "\n"

    @staticmethod
    def _rebaixar_titulos(markdown: str, nivel_base: int) -> str:
        """Garante que títulos internos fiquem abaixo do título do item."""
        def ajustar(correspondencia: re.Match[str]) -> str:
            nivel = max(len(correspondencia.group(1)), nivel_base + 1)
            return f"{'#' * min(nivel, 6)} {correspondencia.group(2)}"

        return re.sub(r"^(#{1,6})\s+(.*)$", ajustar, markdown, flags=re.MULTILINE)

    def _bloco_principal(self, sopa: BeautifulSoup) -> Tag | None:
        return (
            sopa.select_one("#region-main .box.generalbox")
            or sopa.select_one("#region-main #intro")
            or sopa.select_one("#region-main .activity-description")
            or sopa.select_one("#region-main")
        )

    def _substituir_iframes_hospedados(self, bloco: Tag, url_pagina: str, soup: BeautifulSoup) -> None:
        """Troca ``iframe`` de ``assets.univesp.br`` pelo conteúdo HTML correspondente."""
        for quadro in list(bloco.find_all("iframe")):
            origem = urljoin(url_pagina, (quadro.get("src") or "").strip())
            analisada = urlparse(origem)
            if "assets.univesp.br" not in analisada.netloc or not analisada.path.lower().endswith(".html"):
                continue
            try:
                html_hospedado, url_final = self.cliente.buscar_html(origem)
            except httpx.HTTPError as erro_http:
                self.resultado.avisos_execucao.append(f"HTML hospedado indisponível: {origem} ({erro_http})")
                continue
            raiz_hospedada = BeautifulSoup(html_hospedado, "lxml")
            bloco_video = montar_bloco_videoaula(raiz_hospedada, url_final, soup)
            if bloco_video is not None:
                quadro.replace_with(bloco_video)
                continue
            principal = preparar_html_hospedado(raiz_hospedada)
            substituto = soup.new_tag("div")
            for filho in list(principal.contents):
                substituto.append(filho.extract())
            quadro.replace_with(substituto)

    def _coletar_anexos(self, bloco: Tag, url_pagina: str) -> list[tuple[str, str]]:
        encontrados: list[tuple[str, str]] = []
        vistos: set[str] = set()
        for ancora in bloco.find_all("a", href=True):
            url_absoluta = urljoin(url_pagina, ancora["href"].strip())
            analisada = urlparse(url_absoluta)
            if "univesp.br" not in analisada.netloc.lower():
                continue
            if not analisada.path.lower().endswith(EXTENSOES_ANEXO) or url_absoluta in vistos:
                continue
            vistos.add(url_absoluta)
            titulo_interno = ancora.find(["h1", "h2", "h3", "h4", "h5"])
            rotulo = re.sub(
                r"\s+",
                " ",
                (titulo_interno or ancora).get_text(" ", strip=True),
            )
            # Cartões clicáveis trazem parágrafos inteiros: nesse caso usa o nome do arquivo.
            if len(rotulo) > 90:
                rotulo = unquote(Path(analisada.path).stem)
            encontrados.append((rotulo or unquote(Path(analisada.path).name), url_absoluta))
        return encontrados

    def _baixar_e_converter(
        self,
        rotulo: str,
        url: str,
        diretorio_quinzena: Path,
        quinzena: int | None,
        modulo_numero: int | None,
    ) -> tuple[str, Path, str, Path | None] | None:
        """Baixa um anexo e, se for PDF com texto, gera a versão em Markdown."""
        if not self.configuracao.baixar_anexos:
            return None
        nome_original = unquote(Path(urlparse(url).path).name)
        nome_seguro = re.sub(r"[^\w.\-]", "_", nome_original)
        destino = diretorio_quinzena / "anexos" / nome_seguro
        if url in self._anexos_baixados_cache:
            destino = self._anexos_baixados_cache[url]
        elif self.cliente.baixar_arquivo(url, destino):
            self.resultado.anexos_baixados.append(destino)
            self._anexos_baixados_cache[url] = destino
        else:
            self.resultado.avisos_execucao.append(f"Anexo não baixado (tamanho ou erro): {url}")
            return None

        caminho_md: Path | None = None
        if destino.suffix.lower() == ".pdf":
            caminho_md = self._converter_anexo_pdf(
                destino, url, rotulo, diretorio_quinzena, quinzena, modulo_numero
            )
        return rotulo, destino, url, caminho_md

    @staticmethod
    def _identificar_apostila(
        nome_arquivo: str, quinzena: int | None, modulo_numero: int | None
    ) -> tuple[int, int] | None:
        """Retorna (quinzena, módulo) quando o PDF é a apostila acessível do módulo."""
        correspondencia = PADRAO_APOSTILA.search(nome_arquivo)
        if correspondencia:
            return int(correspondencia.group(1)), int(correspondencia.group(2))
        if "apostila" not in nome_arquivo.lower():
            return None
        correspondencia = PADRAO_APOSTILA_ALTERNATIVO.search(nome_arquivo)
        if correspondencia:
            return int(correspondencia.group(1)), int(correspondencia.group(2))
        if quinzena is not None and modulo_numero is not None:
            return quinzena, modulo_numero
        return None

    def _converter_anexo_pdf(
        self,
        caminho_pdf: Path,
        url: str,
        rotulo: str,
        diretorio_quinzena: Path,
        quinzena: int | None,
        modulo_numero: int | None = None,
    ) -> Path | None:
        numeros = self._identificar_apostila(caminho_pdf.name, quinzena, modulo_numero)
        if numeros is not None:
            numero_q, numero_m = numeros
            destino_md = diretorio_quinzena / f"material_base_q{numero_q}_m{numero_m}.md"
            titulo_doc = f"Material-base — Quinzena {numero_q}, Módulo {numero_m}"
        elif quinzena == 8 and "e-book" in caminho_pdf.name.lower():
            destino_md = diretorio_quinzena / "material_base_q8.md"
            titulo_doc = "Material de Revisão — E-book da Quinzena 8"
        else:
            destino_md = diretorio_quinzena / "anexos_md" / f"{gerar_slug_arquivo(caminho_pdf.stem)}.md"
            titulo_doc = f"Texto extraído — {rotulo or caminho_pdf.stem}"

        try:
            resultado = converter_pdf_para_markdown(caminho_pdf)
        except Exception as erro:  # noqa: BLE001 - conversão é melhor esforço
            self.resultado.avisos_execucao.append(f"Falha ao converter {caminho_pdf.name}: {erro}")
            return None
        if resultado is None:
            return None
        texto, paginas = resultado

        cabecalho = [
            f"# {titulo_doc}",
            "",
            f"> **Fonte oficial:** [{caminho_pdf.name}]({url}) — Portable Document Format (PDF) com {paginas} páginas.",
            f"> **Extraído em:** {self.data_extracao} | **Método:** conversão automática do texto do PDF; tabelas e figuras podem exigir conferência no arquivo original.",
            "",
            "---",
            "",
        ]
        documento = "\n".join(cabecalho) + texto
        self._gravar_markdown(destino_md, self._finalizar_documento(documento))
        return destino_md

    # ------------------------------------------------------------------ corpos por tipo
    def _corpo_pagina(
        self,
        modulo: ModuloCurso,
        diretorio_quinzena: Path,
        quinzena: int | None,
        modulo_numero: int | None,
    ) -> tuple[str, list[tuple[str, Path, str, Path | None]]]:
        assert modulo.url is not None
        html_pagina, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_pagina, "lxml")
        bloco = self._bloco_principal(sopa)
        if bloco is None:
            return "_Conteúdo não encontrado na página do AVA._", []

        bloco_copia = BeautifulSoup(str(bloco), "lxml")
        raiz = bloco_copia.body or bloco_copia
        self._substituir_iframes_hospedados(raiz, url_final, bloco_copia)
        converter_blocos_em_paragrafos(raiz)

        anexos: list[tuple[str, Path, str, Path | None]] = []
        for rotulo, url_anexo in self._coletar_anexos(raiz, url_final):
            anexo = self._baixar_e_converter(rotulo, url_anexo, diretorio_quinzena, quinzena, modulo_numero)
            if anexo is not None:
                anexos.append(anexo)

        corpo = sanitizar_html_para_markdown(raiz, url_final).strip()
        return corpo or "_Página sem texto próprio (conteúdo em anexos ou vídeo)._", anexos

    def _corpo_url(
        self,
        modulo: ModuloCurso,
        diretorio_quinzena: Path,
        quinzena: int | None,
        modulo_numero: int | None,
    ) -> tuple[str, list[tuple[str, Path, str, Path | None]]]:
        assert modulo.url is not None
        html_modulo, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_modulo, "lxml")
        ancora_destino = sopa.select_one("#region-main .urlworkaround a[href]")
        url_destino = (
            urljoin(url_final, ancora_destino["href"].strip()) if ancora_destino else url_final
        )
        analisada = urlparse(url_destino)

        if analisada.path.lower().endswith(EXTENSOES_ANEXO):
            anexo = self._baixar_e_converter(modulo.nome, url_destino, diretorio_quinzena, quinzena, modulo_numero)
            return f"Recurso externo: [{modulo.nome}]({url_destino})", [anexo] if anexo else []

        if "assets.univesp.br" in analisada.netloc and analisada.path.lower().endswith(".html"):
            html_destino, url_destino_final = self.cliente.buscar_html(url_destino)
            raiz_destino = BeautifulSoup(html_destino, "lxml")
            bloco_video = montar_bloco_videoaula(raiz_destino, url_destino_final, raiz_destino)
            principal = bloco_video or preparar_html_hospedado(raiz_destino)
            converter_blocos_em_paragrafos(principal)
            return sanitizar_html_para_markdown(principal, url_destino_final).strip(), []

        return f"Recurso externo: [{modulo.nome}]({url_destino})", []

    def _corpo_forum(self, modulo: ModuloCurso) -> str:
        """Lê apenas o enunciado do fórum, nunca as postagens de outras pessoas."""
        assert modulo.url is not None
        html_forum, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_forum, "lxml")
        intro = sopa.select_one("#region-main #intro, #region-main .activity-description")
        if intro is not None and intro.get_text(strip=True):
            converter_blocos_em_paragrafos(intro)
            return sanitizar_html_para_markdown(intro, url_final).strip()
        return "_Fórum sem enunciado fixo (interações de terceiros não são extraídas)._"

    def _corpo_atividade(self, modulo: ModuloCurso) -> str:
        """Lê somente a descrição informativa (``view.php``); nunca inicia tentativa."""
        assert modulo.url is not None
        html_atividade, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_atividade, "lxml")
        intro = sopa.select_one("#region-main #intro, #region-main .activity-description")
        if intro is not None:
            converter_blocos_em_paragrafos(intro)
        descricao = (
            sanitizar_html_para_markdown(intro, url_final).strip()
            if intro is not None and intro.get_text(strip=True)
            else "_Sem descrição pública no AVA._"
        )
        aviso = (
            "_Atividade interativa: o conteúdo interno (enunciados, alternativas e feedbacks) só é "
            "exibido ao iniciar uma tentativa, ação que a automação não executa._"
            if modulo.tipo == "scorm"
            else "_Extração somente leitura: a automação não envia nem inicia tentativas._"
        )
        return f"{descricao}\n\n{aviso}"

    # ------------------------------------------------------------------ finalização
    def _finalizar_documento(self, markdown: str) -> str:
        """Normaliza o texto e injeta legenda de siglas quando necessário."""
        texto = limpar_texto_markdown(markdown)
        legenda = montar_legenda_siglas(texto)
        if not legenda:
            return texto
        linhas = texto.split("\n")
        # Insere a legenda logo após o bloco de citações do cabeçalho (ou após o título).
        posicao = 1
        while posicao < len(linhas) and (linhas[posicao].strip() == "" or linhas[posicao].startswith(">")):
            posicao += 1
        linhas[posicao:posicao] = [legenda, ""]
        return "\n".join(linhas)

    def _gerar_indice(self) -> None:
        raiz = self.configuracao.diretorio_saida
        linhas = [
            f"# Índice da extração — {self.curso.nome_completo}",
            "",
            f"> **Extraído em:** {self.data_extracao} (modo: `{self.configuracao.modo}`)",
            "",
            "| Quinzena | Documento | Arquivo |",
            "| :---: | :--- | :--- |",
        ]
        for quinzena, titulo, caminho in self._documentos_gerados:
            relativo = caminho.relative_to(raiz).as_posix()
            rotulo_q = f"{quinzena:02d}" if quinzena is not None else "geral"
            linhas.append(f"| {rotulo_q} | {escapar_celula_tabela(titulo)} | [{relativo}]({relativo}) |")
        self._gravar_markdown(raiz / "INDICE_EXTRACAO.md", "\n".join(linhas) + "\n")
