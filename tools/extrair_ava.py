# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "beautifulsoup4>=4.12.3",
#     "httpx>=0.28.0",
#     "lxml>=5.3.0",
#     "markdownify>=0.14.1",
#     "python-dotenv>=1.0.1",
#     "pymupdf4llm>=0.0.17",
# ]
# ///
"""Extrator reutilizável de disciplinas do Ambiente Virtual de Aprendizagem (AVA) UNIVESP.

Autentica via fluxo SimpleSAML do Acesso Unificado da Universidade Virtual do Estado
de São Paulo (UNIVESP), consulta a estrutura oficial do curso no Moodle e espelha
o conteúdo em arquivos Markdown limpos e anexos locais.

**Exemplo:**

.. code-block:: bash

    uv run tools/extrair_ava.py --modo piloto
    uv run tools/extrair_ava.py --modo completo --curso DPA005
    uv run tools/extrair_ava.py --modo completo --curso COM170 --saida "<pasta-de-staging>"

Disciplinas organizadas em quinzenas (como a COM170) são detectadas automaticamente e
tratadas por ``tools/extrair_ava_quinzenas.py``; o fluxo em semanas permanece inalterado.

.. note::
   As credenciais são lidas exclusivamente do arquivo ``.env`` na raiz do projeto
   e nunca são exibidas no terminal nem gravadas nos arquivos gerados.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import parse_qs, unquote, urljoin, urlparse

from bs4 import BeautifulSoup, Tag
from dotenv import load_dotenv
import httpx
from markdownify import markdownify


USER_AGENT_PADRAO = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)

LIMITE_TAMANHO_ANEXO_BYTES = 20 * 1024 * 1024

LIGATURAS_ICONES_MATERIAL = {
    "smart_display",
    "headphones",
    "article",
    "menu_book",
    "description",
    "picture_as_pdf",
    "open_in_new",
    "play_circle",
    "video_library",
    "school",
    "quiz",
    "forum",
    "link",
    "download",
    "expand_more",
    "keyboard_arrow_down",
    "arrow_forward",
    "check_circle",
    "info",
    "lightbulb",
    "psychology",
    "accessibility_new",
    "hearing",
    "visibility",
    "extension",
    "auto_stories",
}

MAPA_DESTINO_PADRAO: dict[str, str] = {
    "DPA005": "01 - Primeiro-Semestre/DPA005 - Disciplina Paulista de Acessibilidade e Inclusão",
}


@dataclass(slots=True)
class ConfiguracaoExtracao:
    """Parâmetros operacionais carregados do ambiente e da linha de comando.

    **Exemplo:**

    .. code-block:: python

        configuracao = ConfiguracaoExtracao(
            url_base="https://ava.univesp.br",
            url_login="https://ava.univesp.br/custom/univesp_login.php",
            usuario="ra@aluno.univesp.br",
            senha="***",
            curso_alvo="DPA005",
            diretorio_saida=Path("01 - Primeiro-Semestre/DPA005"),
            modo="piloto",
            semanas_selecionadas={1},
            baixar_anexos=True,
        )
    """

    url_base: str
    url_login: str
    usuario: str
    senha: str
    curso_alvo: str
    diretorio_saida: Path
    modo: str
    semanas_selecionadas: set[int]
    baixar_anexos: bool = True
    incluir_foruns: bool = False


@dataclass(slots=True)
class ModuloCurso:
    """Representa um módulo individual listado em uma seção do Moodle.

    **Exemplo:**

    .. code-block:: python

        modulo = ModuloCurso(
            identificador=292630,
            tipo="page",
            nome="S1 - Introdução",
            url="https://ava.univesp.br/mod/page/view.php?id=292630",
            possui_restricoes=False,
        )
    """

    identificador: int
    tipo: str
    nome: str
    url: str | None
    possui_restricoes: bool = False


@dataclass(slots=True)
class SecaoCurso:
    """Representa uma seção oficial da disciplina no Moodle.

    **Exemplo:**

    .. code-block:: python

        secao = SecaoCurso(
            numero=0,
            identificador=103567,
            titulo="Geral",
            url="https://ava.univesp.br/course/section.php?id=103567",
            modulos=[],
        )
    """

    numero: int
    identificador: int
    titulo: str
    url: str | None
    modulos: list[ModuloCurso] = field(default_factory=list)


@dataclass(slots=True)
class CursoMoodle:
    """Metadados e árvore de seções de um curso matriculado no Moodle.

    **Exemplo:**

    .. code-block:: python

        curso = CursoMoodle(
            identificador=20129,
            nome_curto="DPA005-2026S2B1-T001",
            nome_completo="Disciplina Paulista de Acessibilidade e Inclusão - DPA005 - Turma 001",
            url="https://ava.univesp.br/course/view.php?id=20129",
            secoes=[],
        )
    """

    identificador: int
    nome_curto: str
    nome_completo: str
    url: str
    secoes: list[SecaoCurso] = field(default_factory=list)


@dataclass(slots=True)
class ResultadoExtracao:
    """Consolida os caminhos produzidos durante a execução do extrator.

    **Exemplo:**

    .. code-block:: python

        resultado = ResultadoExtracao()
        resultado.arquivos_gerados.append(Path("README.md"))
    """

    arquivos_gerados: list[Path] = field(default_factory=list)
    anexos_baixados: list[Path] = field(default_factory=list)
    modulos_extraidos: dict[int, Path] = field(default_factory=dict)
    avisos_execucao: list[str] = field(default_factory=list)


def gerar_slug_arquivo(texto: str) -> str:
    """Converte um título livre em nome de arquivo seguro em minúsculas.

    Remove acentos apenas para compor nomes de arquivos portáveis entre sistemas
    operacionais, preservando letras, números e hifens.

    **Exemplo:**

    .. code-block:: python

        slug = gerar_slug_arquivo("Apresentação da disciplina")
        assert slug == "apresentacao-da-disciplina"
    """
    normalizado = unicodedata.normalize("NFKD", texto)
    sem_acentos = "".join(
        caractere for caractere in normalizado if not unicodedata.combining(caractere)
    )
    limpo = re.sub(r"[^a-zA-Z0-9]+", "-", sem_acentos.lower()).strip("-")
    return limpo or "documento"


def extrair_numero_semana(titulo: str) -> int | None:
    """Identifica o número da semana em títulos como ``S1 - ...`` ou ``Semana 1 ...``.

    **Exemplo:**

    .. code-block:: python

        assert extrair_numero_semana("S1 - Introdução") == 1
        assert extrair_numero_semana("Semana 3 - Fórum temático") == 3
        assert extrair_numero_semana("Fórum de dúvidas gerais") is None
    """
    padroes = [
        r"\bS\s*(\d{1,2})\b",
        r"\bSemana\s*(\d{1,2})\b",
    ]
    for padrao in padroes:
        correspondencia = re.search(padrao, titulo, flags=re.IGNORECASE)
        if correspondencia:
            return int(correspondencia.group(1))
    return None


def extrair_numero_atividade(titulo: str) -> int | None:
    """Extrai o índice numérico inicial de atividades avaliativas.

    **Exemplo:**

    .. code-block:: python

        assert extrair_numero_atividade("1 - Atividade Avaliativa") == 1
        assert extrair_numero_atividade("8 - Atividade Avaliativa") == 8
    """
    correspondencia = re.match(r"^\s*(\d{1,2})\s*[-–—]", titulo)
    if correspondencia:
        return int(correspondencia.group(1))
    correspondencia_alt = re.search(r"Atividade\s*(?:Avaliativa\s*)?(\d{1,2})", titulo, re.IGNORECASE)
    if correspondencia_alt:
        return int(correspondencia_alt.group(1))
    return None


def normalizar_url_youtube(url_embed: str) -> str:
    """Converte URLs de iframe ``youtube.com/embed/...`` em link padrão de exibição.

    **Exemplo:**

    .. code-block:: python

        url = normalizar_url_youtube("https://www.youtube.com/embed/YHjL_xmN7go?si=abc")
        assert url == "https://www.youtube.com/watch?v=YHjL_xmN7go"
    """
    url_limpa = url_embed.strip()
    analisada = urlparse(url_limpa)
    if "youtube" not in analisada.netloc and "youtu.be" not in analisada.netloc:
        return url_limpa

    correspondencia = re.search(r"/embed/([A-Za-z0-9_-]{6,})", analisada.path)
    if correspondencia:
        video_id = correspondencia.group(1)
        return f"https://www.youtube.com/watch?v={video_id}"

    parametros = parse_qs(analisada.query)
    if "v" in parametros and parametros["v"]:
        return f"https://www.youtube.com/watch?v={parametros['v'][0]}"

    return url_limpa


def escapar_celula_tabela(texto: str) -> str:
    """Escapa caracteres ``|`` e quebras de linha para preservar colunas em tabelas Markdown.

    **Exemplo:**

    .. code-block:: python

        assert escapar_celula_tabela("Título | Autor") == "Título — Autor"
    """
    limpo = re.sub(r"\s+", " ", texto).strip()
    return limpo.replace(" | ", " — ").replace("|", "\\|")


def limpar_texto_markdown(texto: str) -> str:
    """Normaliza espaçamento, quebras excessivas e artefatos de conversão Markdown.

    **Exemplo:**

    .. code-block:: python

        limpo = limpar_texto_markdown("Linha 1\\n\\n\\n\\nLinha 2   \\n")
        assert limpo == "Linha 1\\n\\nLinha 2\\n"
    """
    texto_normalizado = texto.replace("\r\n", "\n").replace("\r", "\n")
    texto_normalizado = texto_normalizado.replace("\u00a0", " ")
    # Corrige notação LaTeX fragmentada comum no cabeçalho da DPA005
    formula_media_final = r"$MF = (N_1 + 2 \cdot N_2) / 9$"
    texto_normalizado = re.sub(
        r"\\\(\s*MF\s*\\\)\s*\\\(\s*=\(\s*\\\)\s*\\\(\s*N\\?_1\s*\\\)\s*\\\(\s*\+[^)]*?2\\?!?\s*\\\)\s*\\\(\s*N\\?_2\s*\\\)\s*\\\(\s*\)/9\s*\\\)",
        lambda _correspondencia: formula_media_final,
        texto_normalizado,
    )
    # Garante separação quando um link termina imediatamente colado ao texto seguinte
    texto_normalizado = re.sub(r"(\]\([^\)]+\))([A-ZÁÉÍÓÚÂÊÔÃÕÇ])", r"\1\n\n\2", texto_normalizado)
    texto_normalizado = re.sub(r"(\*\*[^*\n]+\*\*)(\[https?://)", r"\1 \2", texto_normalizado)
    linhas_tratadas = [linha.rstrip() for linha in texto_normalizado.split("\n")]
    resultado = "\n".join(linhas_tratadas)
    resultado = re.sub(r"\n{3,}", "\n\n", resultado)
    return resultado.strip() + "\n"


def sanitizar_html_para_markdown(
    bloco_html: Tag,
    url_base_pagina: str,
    remover_cabecalho_disciplina: bool = False,
) -> str:
    """Transforma um fragmento HTML do Moodle em Markdown limpo e autocontido.

    Converte iframes do YouTube em links explícitos, preserva blocos ``<details>``
    como subseções legíveis e remove ícones decorativos ou controles de acessibilidade
    injetados pelo tema do AVA.

    **Exemplo:**

    .. code-block:: python

        sopa = BeautifulSoup("<div><h2>Teste</h2><p>Texto</p></div>", "lxml")
        conteudo = sanitizar_html_para_markdown(sopa.div, "https://ava.univesp.br")
        assert "## Teste" in conteudo
    """
    copia_sopa = BeautifulSoup(str(bloco_html), "lxml")
    raiz = copia_sopa.body or copia_sopa
    if raiz is None:
        return ""

    # Remove elementos sem valor documental (scripts, estilos, ícones decorativos)
    for tag_ruido in raiz.find_all(["script", "style", "noscript", "svg", "button"]):
        tag_ruido.decompose()

    for elemento_icone in raiz.select(
        ".material-symbols-outlined, .material-icons, .fa, .fas, .far, .fab, .sr-only, .visually-hidden"
    ):
        elemento_icone.decompose()

    for span_candidato in list(raiz.find_all("span")):
        texto_span = span_candidato.get_text(strip=True)
        if texto_span in LIGATURAS_ICONES_MATERIAL and not span_candidato.find("a"):
            span_candidato.decompose()

    # Converte iframes em links explícitos antes do markdownify
    for quadro in list(raiz.find_all("iframe")):
        origem = (quadro.get("src") or "").strip()
        if not origem:
            quadro.decompose()
            continue
        url_absoluta = urljoin(url_base_pagina, origem)
        url_video = normalizar_url_youtube(url_absoluta)
        titulo_quadro = (quadro.get("title") or "").strip()
        rotulo_link = (
            f"Assistir vídeo no YouTube — {titulo_quadro}"
            if titulo_quadro and "youtube" not in titulo_quadro.lower()
            else "Assistir vídeo no YouTube"
        )
        paragrafo = copia_sopa.new_tag("p")
        ancora = copia_sopa.new_tag("a", href=url_video)
        ancora.string = f"▶ {rotulo_link}"
        paragrafo.append(ancora)
        quadro.replace_with(paragrafo)

    # Normaliza links relativos, remove controles do Moodle e desempacota cards clicáveis
    for ancora in list(raiz.find_all("a", href=True)):
        destino = ancora["href"].strip()
        if "local/accessibility/resetall.php" in destino:
            ancora.decompose()
            continue
        if destino.startswith("#") or destino.lower().startswith("javascript:"):
            ancora.unwrap()
            continue
        url_resolvida = urljoin(url_base_pagina, destino)
        ancora["href"] = url_resolvida
        # Remove ícones vazios que atrapalham o texto do link
        for imagem_interna in ancora.find_all("img"):
            if not (imagem_interna.get("alt") or "").strip():
                imagem_interna.decompose()
        # Se a âncora envolver blocos (ex.: card com <h2> e <p>), extrai o conteúdo e adiciona link limpo
        if ancora.find(["h1", "h2", "h3", "h4", "h5", "p"]):
            bloco_card = copia_sopa.new_tag("div")
            for filho_card in list(ancora.contents):
                bloco_card.append(filho_card.extract())
            paragrafo_link = copia_sopa.new_tag("p")
            link_explicito = copia_sopa.new_tag("a", href=url_resolvida)
            link_explicito.string = "Acessar material oficial"
            paragrafo_link.append(link_explicito)
            bloco_card.append(paragrafo_link)
            ancora.replace_with(bloco_card)

    # Remove imagens puramente decorativas (sem alt descritivo ou ícones SVG)
    for imagem in list(raiz.find_all("img")):
        origem_img = (imagem.get("src") or "").strip()
        texto_alt = (imagem.get("alt") or "").strip()
        if not texto_alt or "/icones/" in origem_img or "/logos/" in origem_img:
            imagem.decompose()
            continue
        paragrafo_img = copia_sopa.new_tag("p")
        em_tag = copia_sopa.new_tag("em")
        em_tag.string = f"[Descrição da imagem no AVA: {texto_alt}]"
        paragrafo_img.append(em_tag)
        imagem.replace_with(paragrafo_img)

    # Converte <details>/<summary> em estrutura hierárquica clara de Markdown
    for bloco_detalhe in list(raiz.find_all("details")):
        resumo = bloco_detalhe.find("summary")
        container = copia_sopa.new_tag("div")
        if resumo:
            titulo_resumo = re.sub(r"\s+", " ", resumo.get_text(" ", strip=True))
            cabecalho = copia_sopa.new_tag("h3")
            cabecalho.string = titulo_resumo
            container.append(cabecalho)
            resumo.decompose()
        for filho in list(bloco_detalhe.contents):
            container.append(filho.extract())
        bloco_detalhe.replace_with(container)

    # Remove eventual bloco redundante do cabeçalho (Plano de Ensino + Fórmula) no topo de S1..S8
    markdown_bruto = markdownify(
        str(raiz),
        heading_style="ATX",
        bullets="-",
        strip=["div", "section", "article", "span", "main", "figure", "figcaption"],
    )
    markdown_limpo = limpar_texto_markdown(markdown_bruto)

    if remover_cabecalho_disciplina:
        # Se houver título principal H1 da semana, descarta o banner repetitivo anterior a ele
        indice_h1 = markdown_limpo.find("\n# ")
        if markdown_limpo.startswith("# "):
            indice_h1 = 0
        if indice_h1 > 0:
            markdown_limpo = markdown_limpo[indice_h1:].lstrip("\n")

    return markdown_limpo


def extrair_urls_pdfs_oficiais(bloco_html: Tag, url_base_pagina: str) -> list[tuple[str, str]]:
    """Coleta links de arquivos em formato PDF hospedados em domínios oficiais UNIVESP.

    **Exemplo:**

    .. code-block:: python

        sopa = BeautifulSoup('<a href="https://assets.univesp.br/a.pdf">Slides</a>', "lxml")
        pdfs = extrair_urls_pdfs_oficiais(sopa, "https://ava.univesp.br")
        assert len(pdfs) == 1
    """
    encontrados: list[tuple[str, str]] = []
    urls_vistas: set[str] = set()

    for ancora in bloco_html.find_all("a", href=True):
        href_bruto = ancora["href"].strip()
        url_absoluta = urljoin(url_base_pagina, href_bruto)
        analisada = urlparse(url_absoluta)
        if not analisada.path.lower().endswith(".pdf"):
            continue
        if "univesp.br" not in analisada.netloc.lower():
            continue
        if url_absoluta in urls_vistas:
            continue
        urls_vistas.add(url_absoluta)
        rotulo_limpo = ""
        titulo_interno = ancora.find(["h1", "h2", "h3", "h4", "h5"])
        if titulo_interno:
            rotulo_limpo = re.sub(r"\s+", " ", titulo_interno.get_text(" ", strip=True))
        else:
            rotulo_limpo = re.sub(r"\s+", " ", ancora.get_text(" ", strip=True))
        for ligatura in LIGATURAS_ICONES_MATERIAL:
            rotulo_limpo = re.sub(rf"\b{re.escape(ligatura)}\b", "", rotulo_limpo).strip()
        nome_fallback = unquote(Path(analisada.path).name)
        encontrados.append((rotulo_limpo or nome_fallback, url_absoluta))

    return encontrados


class ClienteAvaUnivesp:
    """Cliente HTTP responsável pela autenticação SimpleSAML e consultas no Moodle UNIVESP.

    Gerencia cookies de sessão, chave ``sesskey``, descoberta de cursos matriculados
    e leitura passiva dos módulos do Ambiente Virtual de Aprendizagem (AVA).

    **Exemplo:**

    .. code-block:: python

        with ClienteAvaUnivesp(configuracao) as cliente:
            cliente.autenticar()
            curso = cliente.obter_curso_alvo()
            print(curso.nome_completo)

    .. note::
       O cliente atua estritamente em modo somente leitura para questionários e fóruns,
       nunca iniciando tentativas avaliativas nem publicando mensagens.
    """

    def __init__(self, configuracao: ConfiguracaoExtracao) -> None:
        self.configuracao = configuracao
        self._cliente_http = httpx.Client(
            headers={"User-Agent": USER_AGENT_PADRAO},
            follow_redirects=True,
            timeout=40.0,
        )
        self.sesskey: str = ""
        self.nome_usuario_logado: str = ""

    def __enter__(self) -> ClienteAvaUnivesp:
        return self

    def __exit__(self, tipo_erro: object, valor_erro: object, rastreamento: object) -> None:
        self._cliente_http.close()

    def autenticar(self) -> None:
        """Executa o login unificado via SimpleSAML e valida a sessão no Moodle.

        **Exemplo:**

        .. code-block:: python

            cliente.autenticar()
        """
        resposta_inicial = self._cliente_http.get(self.configuracao.url_login)
        resposta_inicial.raise_for_status()

        correspondencia_saml = re.search(
            r'"(https?:\\/\\/[^"]*univesp_saml\.php[^"]*)"',
            resposta_inicial.text,
        )
        if correspondencia_saml:
            url_saml = correspondencia_saml.group(1).replace("\\/", "/")
        else:
            url_saml = urljoin(
                self.configuracao.url_base,
                "/custom/univesp_saml.php?wantsurl=https%3A%2F%2Fava.univesp.br%2F",
            )

        resposta_atual = self._cliente_http.get(url_saml)
        resposta_atual.raise_for_status()

        for _ in range(8):
            url_corrente = str(resposta_atual.url)
            if self._sessao_autenticada_na_url(url_corrente):
                break

            sopa = BeautifulSoup(resposta_atual.text, "lxml")
            formulario = sopa.find("form")
            if formulario is None:
                break

            action = urljoin(url_corrente, formulario.get("action") or "")
            metodo = (formulario.get("method") or "POST").upper()
            dados_envio = self._montar_payload_formulario(formulario)

            if metodo == "POST":
                resposta_atual = self._cliente_http.post(action, data=dados_envio)
            else:
                resposta_atual = self._cliente_http.get(action, params=dados_envio)
            resposta_atual.raise_for_status()

        resposta_cursos = self._cliente_http.get(
            urljoin(self.configuracao.url_base, "/my/courses.php")
        )
        resposta_cursos.raise_for_status()
        if "univesp_login.php" in str(resposta_cursos.url) or "login.univesp.br" in str(
            resposta_cursos.url
        ):
            raise RuntimeError(
                "Falha na autenticação no AVA UNIVESP. Verifique se AVA_USUARIO e AVA_SENHA "
                "no arquivo .env estão válidos e sem bloqueio temporário."
            )

        correspondencia_sesskey = re.search(r'"sesskey"\s*:\s*"([^"]+)"', resposta_cursos.text)
        if not correspondencia_sesskey:
            raise RuntimeError(
                "Sessão autenticada, mas não foi possível localizar a chave sesskey do Moodle."
            )
        self.sesskey = correspondencia_sesskey.group(1)

        sopa_perfil = BeautifulSoup(resposta_cursos.text, "lxml")
        elemento_nome = sopa_perfil.select_one(
            ".usermenu .usertext, [data-title='profile'], .logininfo a"
        )
        if elemento_nome:
            self.nome_usuario_logado = elemento_nome.get_text(" ", strip=True)

    def _sessao_autenticada_na_url(self, url_corrente: str) -> bool:
        """Verifica se o redirecionamento já retornou autenticado ao domínio do AVA."""
        dominio_base = urlparse(self.configuracao.url_base).netloc.lower()
        dominio_atual = urlparse(url_corrente).netloc.lower()
        return (
            dominio_atual == dominio_base
            and "login" not in url_corrente.lower()
            and "saml" not in url_corrente.lower()
        )

    def _montar_payload_formulario(self, formulario: Tag) -> dict[str, str]:
        """Preenche campos de credenciais e tokens ocultos SAML de um formulário HTML."""
        dados_envio: dict[str, str] = {}
        for campo in formulario.find_all("input"):
            nome_campo = campo.get("name")
            if not nome_campo:
                continue
            tipo_campo = (campo.get("type") or "text").lower()
            if tipo_campo == "password":
                dados_envio[nome_campo] = self.configuracao.senha
            elif tipo_campo in ("text", "email") and (
                not campo.get("value")
                or any(
                    termo in nome_campo.lower()
                    for termo in ("user", "login", "email", "cpf", "id")
                )
            ):
                dados_envio[nome_campo] = self.configuracao.usuario
            elif tipo_campo not in ("checkbox", "radio") and campo.get("value") is not None:
                dados_envio[nome_campo] = campo.get("value", "")
        return dados_envio

    def obter_curso_alvo(self) -> CursoMoodle:
        """Localiza a disciplina configurada e carrega sua árvore oficial de seções e módulos.

        **Exemplo:**

        .. code-block:: python

            curso = cliente.obter_curso_alvo()
            print(len(curso.secoes))
        """
        resposta_cursos = self._chamar_ajax_moodle(
            "core_course_get_enrolled_courses_by_timeline_classification",
            {
                "offset": 0,
                "limit": 0,
                "classification": "all",
                "sort": "fullname",
            },
        )
        cursos_matriculados = resposta_cursos.get("courses", [])
        termo_busca = self.configuracao.curso_alvo.lower()

        curso_encontrado: dict | None = None
        for item_curso in cursos_matriculados:
            texto_identificacao = (
                f"{item_curso.get('shortname', '')} {item_curso.get('fullname', '')}"
            ).lower()
            if termo_busca in texto_identificacao:
                curso_encontrado = item_curso
                break

        if curso_encontrado is None:
            disponiveis = [
                f"{item.get('shortname')} ({item.get('fullname')})"
                for item in cursos_matriculados
            ]
            raise LookupError(
                f"Curso '{self.configuracao.curso_alvo}' não encontrado entre as disciplinas "
                f"matriculadas: {', '.join(disponiveis)}"
            )

        identificador_curso = int(curso_encontrado["id"])
        estado_bruto = self._chamar_ajax_moodle(
            "core_courseformat_get_state",
            {"courseid": identificador_curso},
        )
        estado_curso = json.loads(estado_bruto) if isinstance(estado_bruto, str) else estado_bruto

        mapa_modulos = {
            str(modulo["id"]): ModuloCurso(
                identificador=int(modulo["id"]),
                tipo=str(modulo.get("module") or "desconhecido"),
                nome=str(modulo.get("name") or "").strip(),
                url=modulo.get("url"),
                possui_restricoes=bool(modulo.get("hascmrestrictions")),
            )
            for modulo in estado_curso.get("cm", [])
        }

        secoes: list[SecaoCurso] = []
        for item_secao in estado_curso.get("section", []):
            modulos_secao = [
                mapa_modulos[str(identificador_cm)]
                for identificador_cm in item_secao.get("cmlist", [])
                if str(identificador_cm) in mapa_modulos
            ]
            secoes.append(
                SecaoCurso(
                    numero=int(item_secao.get("number", len(secoes))),
                    identificador=int(item_secao["id"]),
                    titulo=str(item_secao.get("title") or f"Seção {len(secoes)}").strip(),
                    url=item_secao.get("sectionurl"),
                    modulos=modulos_secao,
                )
            )

        return CursoMoodle(
            identificador=identificador_curso,
            nome_curto=str(curso_encontrado.get("shortname") or ""),
            nome_completo=str(curso_encontrado.get("fullname") or ""),
            url=str(curso_encontrado.get("viewurl") or ""),
            secoes=secoes,
        )

    def _chamar_ajax_moodle(self, nome_metodo: str, argumentos: dict) -> dict | str:
        """Invoca um serviço interno ``/lib/ajax/service.php`` autenticado do Moodle."""
        url_servico = urljoin(
            self.configuracao.url_base,
            f"/lib/ajax/service.php?sesskey={self.sesskey}&info={nome_metodo}",
        )
        resposta = self._cliente_http.post(
            url_servico,
            json=[{"index": 0, "methodname": nome_metodo, "args": argumentos}],
        )
        resposta.raise_for_status()
        pacote = resposta.json()
        if not pacote or pacote[0].get("error"):
            raise RuntimeError(f"Erro na chamada AJAX '{nome_metodo}' do Moodle: {pacote}")
        return pacote[0]["data"]

    def buscar_html(self, url: str) -> tuple[str, str]:
        """Obtém o conteúdo HTML e a URL final após redirecionamentos.

        **Exemplo:**

        .. code-block:: python

            html, url_final = cliente.buscar_html("https://ava.univesp.br/mod/page/view.php?id=292630")
        """
        resposta = self._cliente_http.get(url)
        resposta.raise_for_status()
        return resposta.text, str(resposta.url)

    def baixar_arquivo(self, url: str, destino: Path) -> bool:
        """Realiza o download seguro de um anexo oficial respeitando o limite de tamanho.

        **Exemplo:**

        .. code-block:: python

            baixado = cliente.baixar_arquivo(
                "https://assets.univesp.br/disciplinas/dpa/pdf/resumo-visual.pdf",
                Path("resumo-visual.pdf"),
            )
        """
        resposta_cabecalho = self._cliente_http.head(url)
        if resposta_cabecalho.status_code >= 400:
            return False

        tamanho_informado = int(resposta_cabecalho.headers.get("content-length") or 0)
        if tamanho_informado > LIMITE_TAMANHO_ANEXO_BYTES:
            return False

        resposta_arquivo = self._cliente_http.get(url)
        resposta_arquivo.raise_for_status()
        if len(resposta_arquivo.content) > LIMITE_TAMANHO_ANEXO_BYTES:
            return False

        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(resposta_arquivo.content)
        return True


class ExtratorDisciplinaAva:
    """Orquestra a extração estruturada dos módulos de uma disciplina do AVA para Markdown.

    Organiza o conteúdo oficial do Moodle em estrutura plana e centrada no estudo
    (``geral/`` e ``semana-01/`` a ``semana-08/``, reunindo ``conteudo.md``,
    ``atividade.md``, ``caderno.md`` e ``anexos/`` em uma única pasta por semana).

    **Exemplo:**

    .. code-block:: python

        extrator = ExtratorDisciplinaAva(cliente, curso, configuracao)
        resultado = extrator.executar()
        print(len(resultado.arquivos_gerados))
    """

    def __init__(
        self,
        cliente: ClienteAvaUnivesp,
        curso: CursoMoodle,
        configuracao: ConfiguracaoExtracao,
    ) -> None:
        self.cliente = cliente
        self.curso = curso
        self.configuracao = configuracao
        self.resultado = ResultadoExtracao()
        self.data_extracao = datetime.now().strftime("%d/%m/%Y %H:%M")

    def executar(self) -> ResultadoExtracao:
        """Executa a extração conforme o modo selecionado (piloto, semanas ou completo).

        **Exemplo:**

        .. code-block:: python

            resultado = extrator.executar()
        """
        self.configuracao.diretorio_saida.mkdir(parents=True, exist_ok=True)

        mapa_secoes = {
            gerar_slug_arquivo(secao.titulo): secao for secao in self.curso.secoes
        }

        if "geral" in mapa_secoes and self.configuracao.modo in ("piloto", "completo"):
            self._extrair_secao_geral(mapa_secoes["geral"])

        if "semanas" in mapa_secoes:
            self._extrair_secao_semanas(mapa_secoes["semanas"])

        if "foruns" in mapa_secoes and self.configuracao.incluir_foruns:
            self._extrair_secao_foruns(mapa_secoes["foruns"])

        if "atividades" in mapa_secoes:
            self._extrair_secao_atividades(mapa_secoes["atividades"])

        if "certificado" in mapa_secoes and self.configuracao.modo == "completo":
            self._extrair_secao_certificado(mapa_secoes["certificado"])

        self._gerar_readme_disciplina()
        return self.resultado

    def _diretorio_geral(self) -> Path:
        """Retorna o diretório consolidado de documentos gerais da disciplina."""
        return self.configuracao.diretorio_saida / "geral"

    def _diretorio_semana(self, numero_semana: int) -> Path:
        """Retorna o diretório unificado ``semana-XX`` correspondente à semana."""
        return self.configuracao.diretorio_saida / f"semana-{numero_semana:02d}"

    def _gravar_markdown(self, caminho: Path, conteudo: str) -> Path:
        """Persiste arquivo Markdown em UTF-8 garantindo criação dos diretórios pais."""
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(conteudo, encoding="utf-8")
        self.resultado.arquivos_gerados.append(caminho)
        return caminho

    def _baixar_anexos_do_bloco(
        self,
        bloco_html: Tag,
        url_pagina: str,
        diretorio_anexos: Path,
    ) -> list[tuple[str, Path, str]]:
        """Baixa PDFs oficiais referenciados no bloco HTML e retorna metadados locais."""
        if not self.configuracao.baixar_anexos:
            return []

        anexos_salvos: list[tuple[str, Path, str]] = []
        for rotulo, url_pdf in extrair_urls_pdfs_oficiais(bloco_html, url_pagina):
            nome_arquivo = unquote(Path(urlparse(url_pdf).path).name)
            nome_seguro = re.sub(r"[^\w.\-]", "_", nome_arquivo)
            destino = diretorio_anexos / nome_seguro
            if self.cliente.baixar_arquivo(url_pdf, destino):
                self.resultado.anexos_baixados.append(destino)
                anexos_salvos.append((rotulo, destino, url_pdf))
            else:
                self.resultado.avisos_execucao.append(
                    f"Não foi possível baixar o anexo oficial: {url_pdf}"
                )
        return anexos_salvos

    def _extrair_secao_geral(self, secao: SecaoCurso) -> None:
        """Extrai todos os módulos da seção ``Geral`` diretamente para ``geral/``."""
        diretorio_geral = self._diretorio_geral()
        diretorio_anexos = diretorio_geral / "anexos"

        for modulo in secao.modulos:
            if not modulo.url:
                continue

            slug_modulo = gerar_slug_arquivo(modulo.nome)
            caminho_destino = diretorio_geral / f"{slug_modulo}.md"

            if modulo.tipo == "forum":
                conteudo = self._renderizar_forum_avisos(modulo)
                self._gravar_markdown(caminho_destino, conteudo)
                self.resultado.modulos_extraidos[modulo.identificador] = caminho_destino

            elif modulo.tipo == "page":
                conteudo, _, links_plano = self._renderizar_pagina_moodle(
                    modulo=modulo,
                    diretorio_anexos=diretorio_anexos,
                    remover_cabecalho_disciplina=False,
                )
                self._gravar_markdown(caminho_destino, conteudo)
                self.resultado.modulos_extraidos[modulo.identificador] = caminho_destino

                # Se a página contiver o link oficial do Plano de Ensino, extrai como documento dedicado
                for url_plano in links_plano:
                    caminho_plano = diretorio_geral / "plano-de-ensino.md"
                    conteudo_plano = self._renderizar_pagina_externa(
                        titulo="Plano de Ensino Oficial",
                        url_origem=url_plano,
                    )
                    self._gravar_markdown(caminho_plano, conteudo_plano)

            elif modulo.tipo == "url":
                conteudo = self._renderizar_recurso_url(modulo)
                self._gravar_markdown(caminho_destino, conteudo)
                self.resultado.modulos_extraidos[modulo.identificador] = caminho_destino

    def _extrair_secao_semanas(self, secao: SecaoCurso) -> None:
        """Extrai o conteúdo de cada semana para ``semana-XX/conteudo.md`` e extras para ``geral/``."""
        for modulo in secao.modulos:
            if not modulo.url:
                continue

            numero_semana = extrair_numero_semana(modulo.nome)
            if numero_semana is not None:
                if (
                    self.configuracao.modo != "completo"
                    and numero_semana not in self.configuracao.semanas_selecionadas
                ):
                    continue
                diretorio_semana = self._diretorio_semana(numero_semana)
                diretorio_anexos = diretorio_semana / "anexos"
                conteudo, _, _ = self._renderizar_pagina_moodle(
                    modulo=modulo,
                    diretorio_anexos=diretorio_anexos,
                    remover_cabecalho_disciplina=True,
                )
                caminho_semana = self._gravar_markdown(diretorio_semana / "conteudo.md", conteudo)
                self.resultado.modulos_extraidos[modulo.identificador] = caminho_semana
            elif self.configuracao.modo == "completo":
                nome_arquivo_extra = (
                    "avaliacao-da-disciplina.md"
                    if "avaliacao" in gerar_slug_arquivo(modulo.nome)
                    else f"{gerar_slug_arquivo(modulo.nome)}.md"
                )
                conteudo_extra = self._renderizar_recurso_url(modulo)
                caminho_extra = self._gravar_markdown(
                    self._diretorio_geral() / nome_arquivo_extra,
                    conteudo_extra,
                )
                self.resultado.modulos_extraidos[modulo.identificador] = caminho_extra

    def _extrair_secao_foruns(self, secao: SecaoCurso) -> None:
        """Extrai os enunciados oficiais dos fóruns para ``semana-XX/forum.md`` ou ``geral/``."""
        for modulo in secao.modulos:
            if not modulo.url:
                continue

            numero_semana = extrair_numero_semana(modulo.nome)
            if numero_semana is None:
                if self.configuracao.modo != "completo":
                    continue
                conteudo = self._renderizar_forum_tematico(modulo, eh_duvidas_gerais=True)
                caminho_forum = self._gravar_markdown(
                    self._diretorio_geral() / "forum-duvidas-gerais.md",
                    conteudo,
                )
                self.resultado.modulos_extraidos[modulo.identificador] = caminho_forum
                continue

            if (
                self.configuracao.modo != "completo"
                and numero_semana not in self.configuracao.semanas_selecionadas
            ):
                continue

            conteudo = self._renderizar_forum_tematico(modulo, eh_duvidas_gerais=False)
            caminho_forum = self._gravar_markdown(
                self._diretorio_semana(numero_semana) / "forum.md",
                conteudo,
            )
            self.resultado.modulos_extraidos[modulo.identificador] = caminho_forum

    def _extrair_secao_atividades(self, secao: SecaoCurso) -> None:
        """Extrai cada atividade avaliativa em modo somente leitura para ``semana-XX/atividade.md``."""
        for modulo in secao.modulos:
            if not modulo.url:
                continue

            numero_atividade = extrair_numero_atividade(modulo.nome)
            if numero_atividade is None:
                continue

            if (
                self.configuracao.modo != "completo"
                and numero_atividade not in self.configuracao.semanas_selecionadas
            ):
                continue

            conteudo = self._renderizar_questionario_somente_leitura(modulo)
            caminho_atividade = self._gravar_markdown(
                self._diretorio_semana(numero_atividade) / "atividade.md",
                conteudo,
            )
            self.resultado.modulos_extraidos[modulo.identificador] = caminho_atividade

    def _extrair_secao_certificado(self, secao: SecaoCurso) -> None:
        """Registra requisitos e status de emissão em ``geral/certificado.md``."""
        linhas = [
            f"# Certificado ({self.configuracao.curso_alvo})",
            "",
            "> Informações oficiais de emissão no Ambiente Virtual de Aprendizagem (AVA) da Universidade Virtual do Estado de São Paulo (UNIVESP).",
            f"> **Extraído em:** {self.data_extracao}",
            "",
        ]
        for modulo in secao.modulos:
            linhas.append(f"## {modulo.nome}")
            linhas.append("")
            linhas.append(f"- **Link no AVA:** {modulo.url or 'Indisponível'}")
            linhas.append(
                f"- **Restrições de acesso ativas:** {'Sim' if modulo.possui_restricoes else 'Não'}"
            )
            if modulo.url:
                try:
                    html_certificado, _ = self.cliente.buscar_html(modulo.url)
                    sopa = BeautifulSoup(html_certificado, "lxml")
                    regiao = sopa.select_one(
                        "#region-main .box.generalbox, #region-main .activity-description, #region-main .alert"
                    )
                    if regiao and regiao.get_text(strip=True):
                        linhas.append("")
                        linhas.append(sanitizar_html_para_markdown(regiao, modulo.url).rstrip())
                except httpx.HTTPError as erro_http:
                    linhas.append("")
                    linhas.append(
                        f"- **Observação:** Página restrita no momento da extração ({erro_http})."
                    )
        caminho_certificado = self._gravar_markdown(
            self._diretorio_geral() / "certificado.md",
            "\n".join(linhas) + "\n",
        )
        for modulo in secao.modulos:
            self.resultado.modulos_extraidos[modulo.identificador] = caminho_certificado

    def _renderizar_pagina_moodle(
        self,
        modulo: ModuloCurso,
        diretorio_anexos: Path,
        remover_cabecalho_disciplina: bool,
    ) -> tuple[str, list[tuple[str, Path, str]], list[str]]:
        """Extrai o conteúdo completo de um módulo ``mod/page`` e baixa seus anexos PDF."""
        assert modulo.url is not None
        html_pagina, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_pagina, "lxml")

        bloco_conteudo = sopa.select_one("#region-main .box.generalbox")
        if bloco_conteudo is None:
            bloco_conteudo = sopa.select_one("#region-main")

        anexos_baixados: list[tuple[str, Path, str]] = []
        links_plano: list[str] = []
        corpo_markdown = "_Conteúdo não encontrado na página do AVA._\n"

        if bloco_conteudo is not None:
            for ancora in bloco_conteudo.find_all("a", href=True):
                href = ancora["href"].strip()
                if "plano-de-ensino" in href.lower():
                    url_plano = urljoin(url_final, href)
                    if url_plano not in links_plano:
                        links_plano.append(url_plano)

            anexos_baixados = self._baixar_anexos_do_bloco(
                bloco_conteudo,
                url_final,
                diretorio_anexos,
            )
            corpo_markdown = sanitizar_html_para_markdown(
                bloco_conteudo,
                url_final,
                remover_cabecalho_disciplina=remover_cabecalho_disciplina,
            )

        cabecalho = [
            f"# {modulo.nome}",
            "",
            f"> **Origem:** [Abrir página oficial no Ambiente Virtual de Aprendizagem (AVA)]({modulo.url})",
            f"> **Disciplina:** {self.curso.nome_completo} | **Extraído em:** {self.data_extracao}",
            "",
            "---",
            "",
        ]

        bloco_anexos = ""
        if anexos_baixados:
            corpo_markdown = re.sub(r"(\n---\s*)+$", "", corpo_markdown.rstrip()) + "\n"
            linhas_anexos = [
                "",
                "---",
                "",
                "## Anexos Oficiais Baixados",
                "",
                "| Material | Arquivo Local | Link Original |",
                "| :--- | :--- | :--- |",
            ]
            for rotulo, caminho_local, url_original in anexos_baixados:
                relativo = f"anexos/{caminho_local.name}"
                linhas_anexos.append(
                    f"| {escapar_celula_tabela(rotulo)} | [{caminho_local.name}]({relativo}) | [Acessar fonte]({url_original}) |"
                )
            bloco_anexos = "\n".join(linhas_anexos) + "\n"

        return "\n".join(cabecalho) + "\n" + corpo_markdown.lstrip("\n") + bloco_anexos, anexos_baixados, links_plano

    def _renderizar_pagina_externa(self, titulo: str, url_origem: str) -> str:
        """Extrai uma página HTML institucional externa (como Plano de Ensino ou Gabarito)."""
        html_externo, url_final = self.cliente.buscar_html(url_origem)
        sopa = BeautifulSoup(html_externo, "lxml")
        bloco_principal = sopa.select_one("main, article") or sopa.body or sopa
        corpo_markdown = sanitizar_html_para_markdown(bloco_principal, url_final)

        return (
            f"# {titulo}\n\n"
            f"> **Fonte oficial:** [{url_final}]({url_final})\n"
            f"> **Extraído em:** {self.data_extracao}\n\n"
            "---\n\n"
            f"{corpo_markdown}"
        )

    def _renderizar_recurso_url(self, modulo: ModuloCurso) -> str:
        """Resolve um módulo ``mod/url`` e, quando aponta para HTML institucional, extrai seu conteúdo."""
        assert modulo.url is not None
        html_modulo, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_modulo, "lxml")

        url_destino = url_final
        bloco_url = sopa.select_one("#region-main .urlworkaround a[href]")
        if bloco_url and bloco_url.get("href"):
            url_destino = urljoin(url_final, bloco_url["href"].strip())

        linhas = [
            f"# {modulo.nome}",
            "",
            f"> **Origem no Ambiente Virtual de Aprendizagem (AVA):** [Abrir recurso]({modulo.url})",
            f"> **Destino externo:** [{url_destino}]({url_destino})",
            f"> **Extraído em:** {self.data_extracao}",
            "",
            "---",
            "",
        ]

        dominio_destino = urlparse(url_destino).netloc.lower()
        if "assets.univesp.br" in dominio_destino and url_destino.lower().endswith(".html"):
            html_destino, url_destino_final = self.cliente.buscar_html(url_destino)
            sopa_destino = BeautifulSoup(html_destino, "lxml")
            corpo_destino = sopa_destino.body or sopa_destino
            linhas.append(sanitizar_html_para_markdown(corpo_destino, url_destino_final))
        else:
            bloco_intro = sopa.select_one("#region-main #intro, #region-main .activity-description")
            if bloco_intro and bloco_intro.get_text(strip=True):
                linhas.append(sanitizar_html_para_markdown(bloco_intro, url_final))
            else:
                linhas.append(
                    f"Recurso externo vinculado diretamente pelo AVA: [{modulo.nome}]({url_destino})."
                )

        return "\n".join(linhas).rstrip() + "\n"

    def _renderizar_forum_avisos(self, modulo: ModuloCurso) -> str:
        """Extrai todas as publicações oficiais listadas no fórum ``Avisos``."""
        assert modulo.url is not None
        html_lista, url_lista = self.cliente.buscar_html(modulo.url)
        sopa_lista = BeautifulSoup(html_lista, "lxml")

        discussoes_urls: list[tuple[str, str]] = []
        urls_vistas: set[str] = set()
        for linha_tabela in sopa_lista.select("table.discussion-list tbody tr"):
            ancora_topico = linha_tabela.select_one("th a[href*='discuss.php'], td a[href*='discuss.php']")
            if not ancora_topico:
                continue
            href = urljoin(url_lista, ancora_topico["href"].split("#")[0])
            if href in urls_vistas:
                continue
            urls_vistas.add(href)
            discussoes_urls.append((ancora_topico.get_text(" ", strip=True), href))

        linhas = [
            f"# {modulo.nome}",
            "",
            f"> **Origem:** [Abrir fórum de avisos no Ambiente Virtual de Aprendizagem (AVA)]({modulo.url})",
            f"> **Total de comunicados encontrados:** {len(discussoes_urls)} | **Extraído em:** {self.data_extracao}",
            "",
            "---",
            "",
        ]

        if not discussoes_urls:
            linhas.append("_Nenhum comunicado publicado até o momento._")
            return "\n".join(linhas) + "\n"

        for titulo_discussao, url_discussao in discussoes_urls:
            html_discussao, url_final_disc = self.cliente.buscar_html(url_discussao)
            sopa_disc = BeautifulSoup(html_discussao, "lxml")
            primeiro_post = sopa_disc.select_one("article.forum-post-container, div.forumpost")

            linhas.append(f"## {titulo_discussao}")
            linhas.append("")
            linhas.append(f"- **Link direto:** [{url_final_disc}]({url_final_disc})")

            if primeiro_post is not None:
                bloco_autor = primeiro_post.select_one("header .mb-3, .author, address")
                if bloco_autor:
                    texto_autor = re.sub(r"\s+", " ", bloco_autor.get_text(" ", strip=True))
                    linhas.append(f"- **Publicação:** {texto_autor}")
                corpo_post = primeiro_post.select_one(".post-content-container, .posting")
                linhas.append("")
                if corpo_post:
                    linhas.append(sanitizar_html_para_markdown(corpo_post, url_final_disc).rstrip())
            linhas.append("")
            linhas.append("---")
            linhas.append("")

        return "\n".join(linhas).rstrip() + "\n"

    def _renderizar_forum_tematico(self, modulo: ModuloCurso, eh_duvidas_gerais: bool) -> str:
        """Extrai o enunciado oficial de um fórum temático sem replicar postagens de colegas."""
        assert modulo.url is not None
        html_forum, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_forum, "lxml")

        cabecalho_atividade = sopa.select_one("#region-main .activity-header")
        texto_cabecalho = (
            re.sub(r"\s+", " ", cabecalho_atividade.get_text(" ", strip=True))
            if cabecalho_atividade
            else ""
        )

        status_conclusao = "Concluído" if "Concluído" in texto_cabecalho else "Pendente / Em aberto"
        correspondencia_vencimento = re.search(
            r"Vencimento:\s*([^\n]+?)(?:\s{2,}|$)", texto_cabecalho
        )
        vencimento = (
            correspondencia_vencimento.group(1).strip()
            if correspondencia_vencimento
            else "Não informado no cabeçalho"
        )

        enunciado_markdown = ""
        total_postagens = 0
        participacao_aluno = "Não localizada nesta página"

        postagens = sopa.select("article.forum-post-container, div.forumpost")
        if postagens:
            total_postagens = len(postagens)
            primeiro_post = postagens[0]
            corpo_primeiro = primeiro_post.select_one(".post-content-container, .posting")
            if corpo_primeiro:
                enunciado_markdown = sanitizar_html_para_markdown(corpo_primeiro, url_final)

            if self.cliente.nome_usuario_logado:
                nome_busca = self.cliente.nome_usuario_logado.lower()
                for post in postagens[1:]:
                    cabecalho_post = post.select_one("header")
                    if cabecalho_post and nome_busca in cabecalho_post.get_text(" ", strip=True).lower():
                        participacao_aluno = "Participação registrada no AVA"
                        break
        else:
            bloco_intro = sopa.select_one("#region-main #intro, #region-main .activity-description")
            if bloco_intro and bloco_intro.get_text(strip=True):
                enunciado_markdown = sanitizar_html_para_markdown(bloco_intro, url_final)

        if not enunciado_markdown.strip():
            enunciado_markdown = (
                "_Este fórum não possui enunciado fixo adicional além do título da seção._\n"
            )

        linhas = [
            f"# {modulo.nome}",
            "",
            f"> **Origem:** [Abrir fórum no Ambiente Virtual de Aprendizagem (AVA)]({modulo.url})",
            f"> **Disciplina:** {self.curso.nome_completo} | **Extraído em:** {self.data_extracao}",
            "",
            "---",
            "",
            "## Metadados do Fórum",
            "",
            "| Campo | Informação |",
            "| :--- | :--- |",
            f"| **Status de conclusão no AVA** | {status_conclusao} |",
            f"| **Prazo / Vencimento** | {vencimento} |",
        ]

        if not eh_duvidas_gerais:
            linhas.append(f"| **Total de postagens na discussão** | {total_postagens} |")
            linhas.append(f"| **Participação do estudante** | {participacao_aluno} |")

        linhas.extend(
            [
                "",
                "---",
                "",
                "## Enunciado Oficial",
                "",
                enunciado_markdown.rstrip(),
                "",
                "---",
                "",
                "## Espaço para Rascunho de Participação",
                "",
                "*(Reservado para elaboração autoral da resposta conforme diretrizes da disciplina.)*",
                "",
            ]
        )

        return "\n".join(linhas)

    def _renderizar_questionario_somente_leitura(self, modulo: ModuloCurso) -> str:
        """Extrai regras, datas e resumo de tentativas de um ``mod/quiz`` sem iniciar tentativa."""
        assert modulo.url is not None
        html_quiz, url_final = self.cliente.buscar_html(modulo.url)
        sopa = BeautifulSoup(html_quiz, "lxml")

        regiao = sopa.select_one("#region-main") or sopa
        cabecalho = regiao.select_one(".activity-header")
        texto_cabecalho = (
            re.sub(r"\s+", " ", cabecalho.get_text(" ", strip=True)) if cabecalho else ""
        )

        correspondencia_abertura = re.search(
            r"Aberto:\s*(.+?)(?=Fecha:|Olá,|$)", texto_cabecalho
        )
        correspondencia_fechamento = re.search(
            r"Fecha:\s*(.+?)(?=Olá,|Condições|$)", texto_cabecalho
        )
        abertura = correspondencia_abertura.group(1).strip() if correspondencia_abertura else "Não informado"
        fechamento = correspondencia_fechamento.group(1).strip() if correspondencia_fechamento else "Não informado"

        bloco_regras = regiao.select_one(".quizinfo")
        regras_linhas = (
            [
                paragrafo.get_text(" ", strip=True)
                for paragrafo in bloco_regras.find_all("p")
                if paragrafo.get_text(strip=True)
            ]
            if bloco_regras
            else []
        )

        bloco_intro = regiao.select_one("#intro, .activity-description")
        instrucoes_markdown = (
            sanitizar_html_para_markdown(bloco_intro, url_final)
            if bloco_intro and bloco_intro.get_text(strip=True)
            else "_Sem instruções adicionais registradas no cabeçalho da atividade._\n"
        )

        tabela_tentativas = regiao.select_one("table.quizattemptsummary")
        tentativas_markdown = "_Nenhuma tentativa registrada até o momento da extração._"
        if tabela_tentativas:
            tentativas_markdown = sanitizar_html_para_markdown(tabela_tentativas, url_final).rstrip()

        linhas = [
            f"# {modulo.nome}",
            "",
            f"> **Origem:** [Abrir atividade avaliativa no Ambiente Virtual de Aprendizagem (AVA)]({modulo.url})",
            f"> **Modo de extração:** Somente leitura (nenhuma tentativa foi iniciada pela automação).",
            f"> **Extraído em:** {self.data_extracao}",
            "",
            "---",
            "",
            "## Cronograma e Regras Oficiais",
            "",
            "| Parâmetro | Valor |",
            "| :--- | :--- |",
            f"| **Abertura** | {abertura} |",
            f"| **Fechamento** | {fechamento} |",
        ]
        for regra in regras_linhas:
            if ":" in regra:
                chave, valor = regra.split(":", 1)
                linhas.append(f"| **{chave.strip()}** | {valor.strip()} |")
            else:
                linhas.append(f"| **Regra** | {regra} |")

        linhas.extend(
            [
                "",
                "---",
                "",
                "## Instruções Oficiais",
                "",
                instrucoes_markdown.rstrip(),
                "",
                "---",
                "",
                "## Resumo de Tentativas Registradas no AVA",
                "",
                tentativas_markdown,
                "",
            ]
        )

        return "\n".join(linhas)

    def _resolver_caminho_esperado_modulo(self, secao: SecaoCurso, modulo: ModuloCurso) -> Path | None:
        """Retorna o caminho local esperado para um módulo já extraído em execuções anteriores."""
        slug_secao = gerar_slug_arquivo(secao.titulo)
        if slug_secao == "geral":
            return self._diretorio_geral() / f"{gerar_slug_arquivo(modulo.nome)}.md"
        if slug_secao == "semanas":
            numero_semana = extrair_numero_semana(modulo.nome)
            if numero_semana is not None:
                return self._diretorio_semana(numero_semana) / "conteudo.md"
            nome_arquivo = (
                "avaliacao-da-disciplina.md"
                if "avaliacao" in gerar_slug_arquivo(modulo.nome)
                else f"{gerar_slug_arquivo(modulo.nome)}.md"
            )
            return self._diretorio_geral() / nome_arquivo
        if slug_secao == "foruns":
            if not self.configuracao.incluir_foruns:
                return None
            numero_semana = extrair_numero_semana(modulo.nome)
            if numero_semana is not None:
                return self._diretorio_semana(numero_semana) / "forum.md"
            return self._diretorio_geral() / "forum-duvidas-gerais.md"
        if slug_secao == "atividades":
            numero_atividade = extrair_numero_atividade(modulo.nome)
            if numero_atividade is not None:
                return self._diretorio_semana(numero_atividade) / "atividade.md"
        if slug_secao == "certificado":
            return self._diretorio_geral() / "certificado.md"
        return None

    def _gerar_readme_disciplina(self) -> None:
        """Gera o ``README.md`` raiz da disciplina com visão enxuta por semana."""
        diretorio_raiz = self.configuracao.diretorio_saida
        titulo_principal = (
            self.curso.nome_completo
            if self.configuracao.curso_alvo.upper() in self.curso.nome_completo.upper()
            else f"{self.configuracao.curso_alvo} — {self.curso.nome_completo}"
        )

        # Organiza módulos por semana e documentos gerais
        semanas_conteudo: dict[int, ModuloCurso] = {}
        semanas_atividade: dict[int, ModuloCurso] = {}
        documentos_gerais: list[tuple[str, Path | None, str | None]] = []

        for secao in self.curso.secoes:
            slug_secao = gerar_slug_arquivo(secao.titulo)
            if slug_secao == "foruns" and not self.configuracao.incluir_foruns:
                continue
            for modulo in secao.modulos:
                caminho_local = self.resultado.modulos_extraidos.get(modulo.identificador)
                if caminho_local is None:
                    candidato = self._resolver_caminho_esperado_modulo(secao, modulo)
                    if candidato is not None and candidato.is_file():
                        caminho_local = candidato

                if slug_secao == "semanas":
                    numero_semana = extrair_numero_semana(modulo.nome)
                    if numero_semana is not None:
                        semanas_conteudo[numero_semana] = modulo
                    else:
                        documentos_gerais.append((modulo.nome, caminho_local, modulo.url))
                elif slug_secao == "atividades":
                    numero_atividade = extrair_numero_atividade(modulo.nome)
                    if numero_atividade is not None:
                        semanas_atividade[numero_atividade] = modulo
                elif slug_secao in ("geral", "certificado"):
                    documentos_gerais.append((modulo.nome, caminho_local, modulo.url))

        caminho_plano = self._diretorio_geral() / "plano-de-ensino.md"
        if caminho_plano.is_file():
            documentos_gerais.append(("Plano de Ensino Oficial", caminho_plano, None))

        linhas = [
            f"# {titulo_principal}",
            "",
            "> **Instituição:** Universidade Virtual do Estado de São Paulo (UNIVESP)",
            f"> **Código Moodle:** `{self.curso.nome_curto}` | **Ambiente Virtual de Aprendizagem (AVA):** [Abrir disciplina]({self.curso.url})",
            f"> **Última sincronização:** {self.data_extracao} (modo: `{self.configuracao.modo}`)",
            "",
            "---",
            "",
            "## Estrutura da Disciplina",
            "",
            "- `geral/` — Avisos, apresentação, plano de ensino, referências, gabarito, avaliação da disciplina e certificado.",
            "- `semana-01/` a `semana-08/` — Cada semana concentra `conteudo.md` (extraído do AVA), `atividade.md` (regras da atividade avaliativa), `caderno.md` (suas anotações e *Active Recall*) e `anexos/` (arquivos em Portable Document Format (PDF)).",
            "",
            "---",
            "",
            "## Semanas e Atividades",
            "",
            "| Semana | Tema | Conteúdo | Atividade | Caderno | AVA |",
            "| :---: | :--- | :---: | :---: | :---: | :---: |",
        ]

        numeros_semanas = sorted(set(semanas_conteudo.keys()) | set(semanas_atividade.keys()))
        for numero in numeros_semanas:
            pasta_semana = f"semana-{numero:02d}"
            modulo_conteudo = semanas_conteudo.get(numero)
            modulo_atividade = semanas_atividade.get(numero)

            tema = modulo_conteudo.nome if modulo_conteudo else f"Semana {numero:02d}"
            tema_limpo = re.sub(r"^S\d+\s*[-–—]\s*", "", tema).strip()

            arq_conteudo = diretorio_raiz / pasta_semana / "conteudo.md"
            arq_atividade = diretorio_raiz / pasta_semana / "atividade.md"
            arq_caderno = diretorio_raiz / pasta_semana / "caderno.md"

            col_conteudo = f"[Ler]({pasta_semana}/conteudo.md)" if arq_conteudo.is_file() else "—"
            col_atividade = f"[Ver]({pasta_semana}/atividade.md)" if arq_atividade.is_file() else "—"
            col_caderno = f"[Estudar]({pasta_semana}/caderno.md)" if arq_caderno.is_file() else "—"

            links_ava: list[str] = []
            if modulo_conteudo and modulo_conteudo.url:
                links_ava.append(f"[Aula]({modulo_conteudo.url})")
            if modulo_atividade and modulo_atividade.url:
                links_ava.append(f"[Quiz]({modulo_atividade.url})")
            col_ava = " · ".join(links_ava) if links_ava else "—"

            linhas.append(
                f"| **{numero:02d}** | {escapar_celula_tabela(tema_limpo)} | {col_conteudo} | {col_atividade} | {col_caderno} | {col_ava} |"
            )

        linhas.extend(
            [
                "",
                "---",
                "",
                "## Documentos Gerais (`geral/`)",
                "",
                "| Documento | Arquivo Local | Link no AVA |",
                "| :--- | :--- | :---: |",
            ]
        )

        for titulo_doc, caminho_doc, url_doc in documentos_gerais:
            col_local = (
                f"[{caminho_doc.relative_to(diretorio_raiz).as_posix()}]({caminho_doc.relative_to(diretorio_raiz).as_posix()})"
                if caminho_doc is not None and caminho_doc.is_file()
                else "Pendente"
            )
            col_url = f"[Abrir]({url_doc})" if url_doc else "—"
            linhas.append(f"| {escapar_celula_tabela(titulo_doc)} | {col_local} | {col_url} |")

        linhas.extend(
            [
                "",
                "---",
                "",
                "## Como Atualizar via `uv`",
                "",
                "```bash",
                "# Extrair apenas o piloto (geral + semana-01)",
                "uv run tools/extrair_ava.py --modo piloto",
                "",
                "# Extrair semanas específicas (exemplo: semanas 2 a 8)",
                "uv run tools/extrair_ava.py --modo semanas --semanas 2-8",
                "",
                "# Extrair toda a disciplina completa",
                "uv run tools/extrair_ava.py --modo completo",
                "```",
                "",
            ]
        )

        self._gravar_markdown(diretorio_raiz / "README.md", "\n".join(linhas))


def interpretar_semanas(especificacao: str) -> set[int]:
    """Converte uma especificação textual como ``1,2,4-6`` em conjunto de inteiros.

    **Exemplo:**

    .. code-block:: python

        assert interpretar_semanas("1,3-5") == {1, 3, 4, 5}
    """
    semanas: set[int] = set()
    for parte in especificacao.split(","):
        trecho = parte.strip()
        if not trecho:
            continue
        if "-" in trecho:
            inicio_texto, fim_texto = trecho.split("-", 1)
            inicio = int(inicio_texto.strip())
            fim = int(fim_texto.strip())
            semanas.update(range(min(inicio, fim), max(inicio, fim) + 1))
        else:
            semanas.add(int(trecho))
    return semanas


def carregar_variaveis_ambiente(caminho_env: Path) -> None:
    """Carrega variáveis do arquivo ``.env`` tolerando linhas informativas sem chave.

    **Exemplo:**

    .. code-block:: python

        carregar_variaveis_ambiente(Path(".env"))
    """
    if not caminho_env.is_file():
        raise FileNotFoundError(
            f"Arquivo de credenciais '{caminho_env}' não encontrado na raiz do repositório."
        )
    load_dotenv(dotenv_path=caminho_env, override=False)


def construir_parser_cli() -> argparse.ArgumentParser:
    """Define a interface de linha de comando do extrator do AVA UNIVESP.

    **Exemplo:**

    .. code-block:: python

        parser = construir_parser_cli()
        argumentos = parser.parse_args(["--modo", "piloto"])
        assert argumentos.modo == "piloto"
    """
    parser = argparse.ArgumentParser(
        description=(
            "Extrai conteúdo oficial de disciplinas do Ambiente Virtual de Aprendizagem "
            "(AVA) UNIVESP para arquitetura espelhada em Markdown."
        )
    )
    parser.add_argument(
        "--modo",
        choices=["piloto", "semanas", "completo"],
        default="piloto",
        help="Escopo da extração: 'piloto' (Geral + S1), 'semanas' ou 'completo'.",
    )
    parser.add_argument(
        "--semanas",
        default="1",
        help="Lista ou intervalo de semanas quando --modo=semanas (ex.: '2-8' ou '1,3,5').",
    )
    parser.add_argument(
        "--quinzenas",
        default=None,
        help="Lista ou intervalo de quinzenas para disciplinas em quinzenas (ex.: '8' ou '1-8').",
    )
    parser.add_argument(
        "--curso",
        default=None,
        help="Código da disciplina alvo (padrão: AVA_CURSO_ALVO do .env).",
    )
    parser.add_argument(
        "--saida",
        default=None,
        help="Diretório de saída da disciplina (padrão: mapeado automaticamente pelo código).",
    )
    parser.add_argument(
        "--sem-anexos",
        action="store_true",
        help="Não baixa arquivos PDF oficiais, mantendo apenas os links em Markdown.",
    )
    parser.add_argument(
        "--incluir-foruns",
        action="store_true",
        help="Inclui a seção de Fóruns na extração (omitida por padrão).",
    )
    return parser


def main() -> int:
    """Ponto de entrada principal da automação de extração do AVA UNIVESP.

    **Exemplo:**

    .. code-block:: python

        codigo_saida = main()
    """
    raiz_repositorio = Path(__file__).resolve().parent.parent
    carregar_variaveis_ambiente(raiz_repositorio / ".env")

    parser = construir_parser_cli()
    argumentos = parser.parse_args()

    url_base = os.environ.get("AVA_BASE_URL", "https://ava.univesp.br").strip()
    url_login = os.environ.get(
        "AVA_LOGIN_URL", "https://ava.univesp.br/custom/univesp_login.php"
    ).strip()
    usuario = os.environ.get("AVA_USUARIO", "").strip()
    senha = os.environ.get("AVA_SENHA", "").strip()
    curso_alvo = (argumentos.curso or os.environ.get("AVA_CURSO_ALVO", "DPA005")).strip()

    if not usuario or not senha:
        print(
            "Erro: AVA_USUARIO e AVA_SENHA precisam estar definidos no arquivo .env.",
            file=sys.stderr,
        )
        return 1

    if argumentos.saida:
        diretorio_saida = Path(argumentos.saida)
        if not diretorio_saida.is_absolute():
            diretorio_saida = raiz_repositorio / diretorio_saida
    elif curso_alvo.upper() in MAPA_DESTINO_PADRAO:
        diretorio_saida = raiz_repositorio / MAPA_DESTINO_PADRAO[curso_alvo.upper()]
    else:
        diretorio_saida = raiz_repositorio / f"extracao-{gerar_slug_arquivo(curso_alvo)}"

    if argumentos.quinzenas:
        semanas_selecionadas = interpretar_semanas(argumentos.quinzenas)
    elif argumentos.modo == "piloto":
        semanas_selecionadas = {1}
    elif argumentos.modo == "completo":
        semanas_selecionadas = set(range(1, 20))
    else:
        semanas_selecionadas = interpretar_semanas(argumentos.semanas)

    configuracao = ConfiguracaoExtracao(
        url_base=url_base,
        url_login=url_login,
        usuario=usuario,
        senha=senha,
        curso_alvo=curso_alvo,
        diretorio_saida=diretorio_saida,
        modo=argumentos.modo,
        semanas_selecionadas=semanas_selecionadas,
        baixar_anexos=not argumentos.sem_anexos,
        incluir_foruns=argumentos.incluir_foruns,
    )

    print(f"Iniciando extração do AVA UNIVESP | Curso: {curso_alvo} | Modo: {argumentos.modo}")
    with ClienteAvaUnivesp(configuracao) as cliente:
        cliente.autenticar()
        print("Autenticação SimpleSAML concluída com sucesso.")

        curso = cliente.obter_curso_alvo()
        print(
            f"Disciplina localizada: {curso.nome_completo} "
            f"({len(curso.secoes)} seções oficiais)."
        )

        sys.modules.setdefault("extrair_ava", sys.modules[__name__])
        from extrair_ava_quinzenas import ExtratorQuinzenasAva, eh_curso_em_quinzenas

        if eh_curso_em_quinzenas(curso):
            if argumentos.quinzenas and argumentos.modo == "piloto":
                configuracao.modo = "semanas"
            print("Layout em quinzenas detectado; usando extrator de quinzenas.")
            extrator = ExtratorQuinzenasAva(cliente, curso, configuracao)
        else:
            extrator = ExtratorDisciplinaAva(cliente, curso, configuracao)
        resultado = extrator.executar()

    print(
        f"Extração concluída: {len(resultado.arquivos_gerados)} arquivos Markdown e "
        f"{len(resultado.anexos_baixados)} anexos PDF gerados em:\n  {diretorio_saida}"
    )
    if resultado.avisos_execucao:
        print("Avisos registrados:")
        for aviso in resultado.avisos_execucao:
            print(f"  - {aviso}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
