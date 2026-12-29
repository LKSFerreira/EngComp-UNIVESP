# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright>=1.51"]
# ///
"""Extrator reutilizável do CC50 (Fundação Estudar) para Markdown.

Usa a sessão aberta manualmente pelo dono da conta (skill ``login_sessao_navegador``)
e só abre os tópicos que ele marcou como concluídos na plataforma.

**Exemplo:**

.. code-block:: bash

    uv run tools/extrair_cc50.py listar
    uv run tools/extrair_cc50.py extrair

.. note::
   A marca de concluído é conferida duas vezes: na lista do curso, antes de abrir o tópico,
   e no próprio tópico, antes de gravar. Títulos pendentes nunca são exibidos.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import time
import unicodedata
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

RAIZ_REPOSITORIO = Path(__file__).resolve().parent.parent
PASTA_CURSO = RAIZ_REPOSITORIO / "Cursos-Complementares" / "CC50 - Ciência da Computação de Harvard"
ENDERECO_BASE = "https://ead.estudar.org.br"
ENDERECO_CURSO = f"{ENDERECO_BASE}/c/cc50-o-curso-de-ciencia-da-computacao-de-harvard-no-brasil"
IDENTIFICADOR_CURSO = 1048595
IDENTIFICADOR_PLAYLIST = "PLXSX209johrU"
PAUSA_ENTRE_TOPICOS_SEGUNDOS = 2
TEMPO_LIMITE_MILISSEGUNDOS = 25_000

VIDEOS_DUBLADOS: dict[str, str] = {
    "0": "GHZzYAy4NKA",
    "1": "eepzDoovmAw",
    "2": "vdCJU-1mB-A",
    "3": "1dV61IMUwIc",
    "4": "DweS4KseeDE",
    "5": "pttqNxchp9k",
    "6": "iIG8j9kWlIY",
    "6.5": "YFzkVvjiPmM",
    "7": "Samqz7iHwPM",
    "8": "i_GmZgveqpw",
    "9": "Uddye35TNp4",
}

PADRAO_MODULO = re.compile(r"^M[óo]dulo\s+(\d+(?:\.\d+)?)\s*:\s*(.+)$", re.IGNORECASE)
PADRAO_AULA = re.compile(r"^Aula\b", re.IGNORECASE)
PADRAO_EXERCICIO = re.compile(r"^(Exerc[íi]cio|Laborat[óo]rio)\s+(\d+)\s*:\s*(.+)$", re.IGNORECASE)
PADRAO_GERAL_EXERCICIOS = re.compile(r"^(Instru[çc][õo]es|Exerc[íi]cios)\b", re.IGNORECASE)
PADRAO_BLOCO = re.compile(r"<!-- topico:(\d+) -->\n(.*?)\n<!-- /topico:\1 -->", re.DOTALL)
PADRAO_PROGRESSO = re.compile(r"<!-- progresso -->.*?<!-- /progresso -->", re.DOTALL)
EXTENSOES_IMAGEM = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/gif": ".gif",
    "image/webp": ".webp",
    "image/svg+xml": ".svg",
}
TIPOS_VIDEO = {"embed", "video", "iframe", "youtube"}


class ErroExtracao(RuntimeError):
    """Falha que impede a extração e deve ser mostrada ao usuário."""


@dataclass(frozen=True)
class Topico:
    """Tópico do curso, com a marca de conclusão informada pela plataforma."""

    identificador: int
    nome: str
    concluido: bool


@dataclass(frozen=True)
class Secao:
    """Seção do curso e os seus tópicos, na ordem da plataforma."""

    identificador: int
    nome: str
    topicos: list[Topico]

    @property
    def concluidos(self) -> list[Topico]:
        return [topico for topico in self.topicos if topico.concluido]

    @property
    def numero_modulo(self) -> str | None:
        correspondencia = PADRAO_MODULO.match(self.nome)
        return correspondencia.group(1) if correspondencia else None


@dataclass
class Conversao:
    """Estado da conversão de um tópico.

    ``objetos`` associa o código ``sgid`` de um bloco incorporado aos seus dados reais.
    """

    objetos: dict[str, dict[str, Any]] = field(default_factory=dict)
    avisos: list[str] = field(default_factory=list)
    imagens: list[str] = field(default_factory=list)


def gerar_slug(texto: str) -> str:
    """Converte um título em nome de arquivo ou pasta sem acentos."""
    sem_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acentos.lower()).strip("-")


def interpretar_secoes(dados_curso: dict[str, Any]) -> list[Secao]:
    """Converte a resposta da plataforma; somente ``completed: true`` conta como concluído."""
    return [
        Secao(
            identificador=secao["id"],
            nome=secao["name"].strip(),
            topicos=[
                Topico(licao["id"], licao["name"].strip(), licao.get("completed") is True)
                for licao in secao["lessons"]
            ],
        )
        for secao in dados_curso["course_sections"]
    ]


def obter_pasta_secao(secao: Secao) -> Path:
    """Define a pasta: ``modulo-NN-tema`` para módulos e ``geral`` para as demais seções."""
    correspondencia = PADRAO_MODULO.match(secao.nome)
    if correspondencia is None:
        return Path("geral")
    inteiro, _, decimal = correspondencia.group(1).partition(".")
    numero = f"{int(inteiro):02d}" + (f"-{decimal}" if decimal else "")
    return Path(f"modulo-{numero}-{gerar_slug(correspondencia.group(2))}")


def obter_destino(secao: Secao, topico: Topico) -> Path:
    """Define o arquivo de cada tópico conforme a seção e o tipo de conteúdo."""
    pasta = obter_pasta_secao(secao)
    if secao.numero_modulo is None:
        return pasta / f"{gerar_slug(topico.nome)}.md"

    exercicio = PADRAO_EXERCICIO.match(topico.nome)
    if exercicio:
        tipo, numero, titulo = exercicio.groups()
        prefixo = "laboratorio-" if tipo.lower().startswith("lab") else ""
        nome_pasta = f"{prefixo}{int(numero):02d}-{gerar_slug(titulo)}"
        return pasta / "exercicios" / nome_pasta / "enunciado.md"
    if PADRAO_GERAL_EXERCICIOS.match(topico.nome):
        return pasta / "exercicios" / "instrucoes.md"
    return pasta / "conteudo.md"


def montar_endereco_dublado(numero_modulo: str | None) -> str | None:
    video = VIDEOS_DUBLADOS.get(numero_modulo or "")
    return f"https://www.youtube.com/watch?v={video}&list={IDENTIFICADOR_PLAYLIST}" if video else None


def aplicar_marcas(texto: str, marcas: list[dict[str, Any]]) -> str:
    """Aplica negrito, itálico, código e link, preservando os espaços das pontas."""
    miolo = texto.strip()
    if not miolo:
        return texto
    inicio = texto[: len(texto) - len(texto.lstrip())]
    fim = texto[len(texto.rstrip()) :]
    tipos = {marca["type"]: marca.get("attrs") or {} for marca in marcas}
    for tipo, delimitador in (("code", "`"), ("bold", "**"), ("italic", "*"), ("strike", "~~")):
        if tipo in tipos:
            miolo = f"{delimitador}{miolo}{delimitador}"
    if tipos.get("link", {}).get("href"):
        miolo = f"[{miolo}](<{tipos['link']['href']}>)"
    return f"{inicio}{miolo}{fim}"


def converter_linha(nos: list[dict[str, Any]], conversao: Conversao) -> str:
    partes: list[str] = []
    for no in nos:
        if no["type"] == "text":
            partes.append(aplicar_marcas(no.get("text", ""), no.get("marks") or []))
        elif no["type"] in ("hardBreak", "hard_break"):
            partes.append("  \n")
        else:
            partes.append(converter_bloco(no, conversao))
    return "".join(partes)


def converter_lista(no: dict[str, Any], conversao: Conversao, ordenada: bool) -> str:
    linhas: list[str] = []
    for posicao, item in enumerate(no.get("content") or [], start=1):
        marcador = f"{posicao}. " if ordenada else "- "
        blocos = [converter_bloco(filho, conversao) for filho in item.get("content") or []]
        texto = "\n".join(bloco for bloco in blocos if bloco)
        linhas.append(marcador + texto.replace("\n", "\n" + " " * len(marcador)))
    return "\n".join(linhas)


def extrair_texto_puro(no: dict[str, Any]) -> str:
    return no.get("text", "") + "".join(extrair_texto_puro(filho) for filho in no.get("content") or [])


def localizar_endereco(atributos: dict[str, Any]) -> str | None:
    for chave in ("src", "url", "href"):
        valor = atributos.get(chave)
        if isinstance(valor, str) and valor.startswith("http"):
            return valor
    return None


def converter_bloco(no: dict[str, Any], conversao: Conversao) -> str:
    """Converte um bloco do editor da plataforma; tipos desconhecidos geram aviso, nunca silêncio."""
    tipo = no["type"]
    filhos = no.get("content") or []
    atributos = no.get("attrs") or {}

    if tipo == "doc":
        return "\n\n".join(bloco for filho in filhos if (bloco := converter_bloco(filho, conversao)))
    if tipo == "paragraph":
        return converter_linha(filhos, conversao).strip()
    if tipo == "heading":
        nivel = min(int(atributos.get("level", 2)) + 1, 6)
        titulo = converter_linha(filhos, conversao).strip()
        return f"{'#' * nivel} {titulo}" if titulo else ""
    if tipo in ("bulletList", "bullet_list"):
        return converter_lista(no, conversao, ordenada=False)
    if tipo in ("orderedList", "ordered_list"):
        return converter_lista(no, conversao, ordenada=True)
    if tipo == "blockquote":
        citacao = "\n\n".join(converter_bloco(filho, conversao) for filho in filhos)
        return "\n".join(f"> {linha}".rstrip() for linha in citacao.split("\n"))
    if tipo in ("codeBlock", "code_block"):
        return f"```{atributos.get('language') or ''}\n{extrair_texto_puro(no)}\n```"
    if tipo in ("horizontalRule", "horizontal_rule"):
        return "---"

    atributos = atributos | conversao.objetos.get(atributos.get("sgid") or "", {})
    endereco = localizar_endereco(atributos)
    if endereco and tipo == "image":
        conversao.imagens.append(endereco)
        return f"![{atributos.get('alt') or 'Imagem'}](<{endereco}>)"
    if endereco:
        eh_video = tipo in TIPOS_VIDEO and atributos.get("embed_type", "video") == "video"
        titulo = atributos.get("title") or ("Assistir ao vídeo" if eh_video else "Abrir conteúdo")
        return f"{'▶️' if eh_video else '🔗'} [{titulo}](<{endereco}>)"

    conversao.avisos.append(f"bloco '{tipo}' sem conversão (atributos: {sorted(atributos)})")
    texto = extrair_texto_puro(no)
    return f"{texto}\n\n> ⚠️ Bloco `{tipo}` não convertido. Confira na plataforma.".strip()


def obter_video_plataforma(dados: dict[str, Any]) -> str | None:
    """Lê o vídeo de destaque do tópico, que a plataforma envia fora do texto."""
    endereco = (dados.get("featured_media_embed") or {}).get("content")
    return endereco if isinstance(endereco, str) and endereco.startswith("http") else None


def guardar_imagens(
    corpo: str,
    imagens: list[str],
    prefixo: str,
    pasta_anexos: Path,
    pasta_documento: Path,
    baixar: Callable[[str], tuple[bytes, str]],
) -> tuple[str, list[str]]:
    """Troca imagens remotas por cópias locais; em caso de falha, mantém o link e avisa."""
    avisos: list[str] = []
    for posicao, endereco in enumerate(dict.fromkeys(imagens), start=1):
        nome = f"{prefixo}-{posicao:02d}"
        caminho = next(iter(pasta_anexos.glob(f"{nome}.*")), None)
        if caminho is None:
            try:
                conteudo, tipo = baixar(endereco)
            except OSError as erro:
                avisos.append(f"imagem {posicao} não baixada ({erro})")
                continue
            if tipo not in EXTENSOES_IMAGEM:
                avisos.append(f"imagem {posicao} com tipo inesperado ({tipo}); link remoto mantido")
                continue
            pasta_anexos.mkdir(parents=True, exist_ok=True)
            caminho = pasta_anexos / f"{nome}{EXTENSOES_IMAGEM[tipo]}"
            caminho.write_bytes(conteudo)
        relativo = Path(os.path.relpath(caminho, pasta_documento)).as_posix()
        corpo = corpo.replace(f"](<{endereco}>)", f"](<{relativo}>)")
    return corpo, avisos


def montar_bloco_topico(secao: Secao, topico: Topico, corpo: str, video: str | None = None) -> str:
    """Monta o trecho de um tópico, com o vídeo dublado no lugar do original nas aulas."""
    origem = f"{ENDERECO_CURSO}/sections/{secao.identificador}/lessons/{topico.identificador}"
    partes = [f"## {topico.nome}", f"[Abrir na plataforma]({origem})"]
    if PADRAO_AULA.match(topico.nome):
        paragrafos = corpo.split("\n\n")
        corpo = "\n\n".join(
            paragrafo for paragrafo in paragrafos
            if "materiais.estudarfora.org.br/curso-prep-" not in paragrafo.lower()
            and not paragrafo.lstrip("* ").startswith("Gostou da aula? E se você fosse assistir ao vivo?")
        )
        dublado = montar_endereco_dublado(secao.numero_modulo)
        if dublado:
            partes.append(f"▶️ **[Assistir à aula dublada em pt-BR]({dublado})**")
            video = None
        else:
            partes.append("> ⚠️ Esta aula não tem vídeo dublado na playlist; use o da plataforma.")
    if video:
        partes.append(f"▶️ [Assistir ao vídeo]({video})")
    if corpo:
        partes.append(corpo)
    conteudo = "\n\n".join(partes)
    return f"<!-- topico:{topico.identificador} -->\n{conteudo}\n<!-- /topico:{topico.identificador} -->"


def mesclar_blocos(texto_atual: str, secao: Secao, novos: dict[int, str]) -> str:
    """Atualiza os blocos extraídos e mantém os já gravados, na ordem da plataforma."""
    blocos = {int(achado.group(1)): achado.group(0) for achado in PADRAO_BLOCO.finditer(texto_atual)}
    blocos |= novos
    ordem = [topico.identificador for topico in secao.topicos]
    ordenados = sorted(blocos, key=lambda chave: ordem.index(chave) if chave in ordem else len(ordem))
    origem = (
        "Extraído da plataforma do CC50 (Fundação Estudar), com base no CS50 de Harvard. "
        "Licença [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br)."
        if secao.numero_modulo
        else "Texto da Fundação Estudar, extraído da plataforma do CC50."
    )
    cabecalho = (
        f"# {secao.nome}\n\n> {origem}\n"
        "> Arquivo gerado por `tools/extrair_cc50.py`; anote no caderno, não aqui."
    )
    return "\n\n".join([cabecalho, *(blocos[chave] for chave in ordenados)]) + "\n"


def montar_caderno(secao: Secao) -> str:
    return f"""# Caderno — {secao.nome}

> Este arquivo é seu: a ferramenta de extração o cria uma única vez e nunca o altera.

## 1. Active Recall (responder SEM consultar o material)

* **P1:**
* **R1:**

* **P2:**
* **R2:**

* **P3:** (aplicação prática)
* **R3:**

## 2. Resumo em Minhas Palavras (máx. 5 frases)

## 3. Mapa de Conexões

| Conceito | Se conecta com... | Como? |
|----------|-------------------|-------|
| | | |

## 4. Anotações da Aula

## 5. Dúvidas Restantes
"""


def gravar_se_mudou(caminho: Path, texto: str) -> bool:
    if caminho.exists() and caminho.read_text(encoding="utf-8") == texto:
        return False
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8", newline="\n")
    return True


def montar_progresso(secoes: list[Secao], pasta_curso: Path) -> str:
    """Monta o painel do README somente com nomes de seções e contagens."""
    linhas = ["| Seção | Vídeo dublado | Concluídos | Status |", "|---|:-:|:-:|:-:|"]
    for secao in secoes:
        feitos, total = len(secao.concluidos), len(secao.topicos)
        status = "🟢 Completa" if feitos == total else "🔵 Em andamento" if feitos else "⚫ Pendente"
        pasta = obter_pasta_secao(secao)
        nome = f"[{secao.nome}](./{pasta.as_posix()}/)" if feitos and (pasta_curso / pasta).exists() else secao.nome
        dublado = montar_endereco_dublado(secao.numero_modulo)
        linhas.append(f"| {nome} | {f'[Assistir]({dublado})' if dublado else '—'} | {feitos}/{total} | {status} |")
    return "<!-- progresso -->\n" + "\n".join(linhas) + "\n<!-- /progresso -->"


def atualizar_painel(secoes: list[Secao], pasta_curso: Path) -> bool:
    caminho = pasta_curso / "README.md"
    texto = caminho.read_text(encoding="utf-8")
    if not PADRAO_PROGRESSO.search(texto):
        raise ErroExtracao("O README do curso não tem os marcadores de progresso.")
    painel = montar_progresso(secoes, pasta_curso)
    return gravar_se_mudou(caminho, PADRAO_PROGRESSO.sub(lambda _: painel, texto))


def extrair_concluidos(
    secoes: list[Secao],
    buscar_topico: Callable[[Secao, Topico], dict[str, Any]],
    pasta_curso: Path,
    baixar: Callable[[str], tuple[bytes, str]],
) -> tuple[list[Path], list[str]]:
    """Extrai apenas tópicos concluídos e devolve os arquivos alterados e os avisos."""
    alterados: list[Path] = []
    avisos: list[str] = []
    for secao in secoes:
        blocos_por_arquivo: dict[Path, dict[int, str]] = {}
        for topico in secao.concluidos:
            dados = buscar_topico(secao, topico)
            if dados.get("completed") is not True:
                avisos.append(f"{topico.nome}: deixou de estar concluído; ignorado")
                continue
            texto_rico = dados.get("serialized_rich_text_body") or dados.get("rich_text_body") or {}
            documento = texto_rico.get("body")
            conversao = Conversao(objetos=texto_rico.get("sgids_to_object_map") or {})
            corpo = converter_bloco(documento, conversao) if documento else ""
            video = obter_video_plataforma(dados)
            if not corpo and not video:
                avisos.append(f"{topico.nome}: sem texto nem vídeo extraível; confira na plataforma")
            if dados.get("quantidade_anexos"):
                avisos.append(f"{topico.nome}: {dados['quantidade_anexos']} anexo(s) não baixado(s)")
            avisos.extend(f"{topico.nome}: {aviso}" for aviso in conversao.avisos)
            destino = obter_destino(secao, topico)
            corpo, avisos_imagens = guardar_imagens(
                corpo,
                conversao.imagens,
                gerar_slug(topico.nome),
                pasta_curso / obter_pasta_secao(secao) / "anexos",
                (pasta_curso / destino).parent,
                baixar,
            )
            avisos.extend(f"{topico.nome}: {aviso}" for aviso in avisos_imagens)
            bloco = montar_bloco_topico(secao, topico, corpo, video)
            blocos_por_arquivo.setdefault(destino, {})[topico.identificador] = bloco

        for destino, blocos in blocos_por_arquivo.items():
            caminho = pasta_curso / destino
            texto_atual = caminho.read_text(encoding="utf-8") if caminho.exists() else ""
            if gravar_se_mudou(caminho, mesclar_blocos(texto_atual, secao, blocos)):
                alterados.append(destino)

        caderno = obter_pasta_secao(secao) / "caderno.md"
        if blocos_por_arquivo and secao.numero_modulo and not (pasta_curso / caderno).exists():
            gravar_se_mudou(pasta_curso / caderno, montar_caderno(secao))
            alterados.append(caderno)
    return alterados, avisos


def obter_pasta_perfil() -> Path:
    raiz = Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".local" / "share")
    pasta = raiz / "EngComp-CC50" / "perfil-navegador"
    orientacao = "Use a skill login_sessao_navegador com --projeto EngComp-CC50."
    if not pasta.exists():
        raise ErroExtracao(f"Sessão não encontrada. {orientacao}")
    if any(os.path.lexists(pasta / trava) for trava in ("lockfile", "SingletonLock")):
        raise ErroExtracao("A janela da sessão está aberta. Feche-a e tente de novo.")
    return pasta


def executar(comando: str, janela_visivel: bool) -> int:
    from playwright.sync_api import Error as ErroPlaywright
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        contexto = playwright.chromium.launch_persistent_context(
            str(obter_pasta_perfil()), channel="msedge", headless=not janela_visivel
        )
        try:
            pagina = contexto.pages[0] if contexto.pages else contexto.new_page()
            pagina.goto(ENDERECO_CURSO, wait_until="domcontentloaded", timeout=TEMPO_LIMITE_MILISSEGUNDOS)

            def ler_json(caminho: str) -> dict[str, Any]:
                resposta = pagina.evaluate(
                    """async caminho => {
                        const resposta = await fetch(caminho, {headers: {Accept: 'application/json'}});
                        const ehJson = (resposta.headers.get('content-type') || '').includes('json');
                        return {status: resposta.status, dados: resposta.ok && ehJson ? await resposta.json() : null};
                    }""",
                    caminho,
                )
                if resposta["dados"] is None:
                    raise ErroExtracao(
                        f"A plataforma respondeu {resposta['status']}. A sessão pode ter expirado ou o acesso foi recusado."
                    )
                return resposta["dados"]

            def buscar_topico(secao: Secao, topico: Topico) -> dict[str, Any]:
                time.sleep(PAUSA_ENTRE_TOPICOS_SEGUNDOS)
                raiz_curso = f"/internal_api/courses/{IDENTIFICADOR_CURSO}"
                dados = ler_json(f"{raiz_curso}/sections/{secao.identificador}/lessons/{topico.identificador}")
                anexos = ler_json(f"{raiz_curso}/lessons/{topico.identificador}/files?per_page=20&page=1")
                return dados | {"quantidade_anexos": anexos.get("count", 0)}

            def baixar_imagem(endereco: str) -> tuple[bytes, str]:
                try:
                    resposta = contexto.request.get(endereco, timeout=TEMPO_LIMITE_MILISSEGUNDOS)
                except ErroPlaywright as erro:
                    raise OSError("falha de rede") from erro
                if not resposta.ok:
                    raise OSError(f"resposta {resposta.status}")
                return resposta.body(), resposta.headers.get("content-type", "").split(";")[0]

            dados_curso = ler_json(f"/internal_api/spaces/{IDENTIFICADOR_CURSO}")
            if "course_sections" not in dados_curso:
                raise ErroExtracao("A plataforma não devolveu os tópicos. A sessão pode ter expirado.")
            secoes = interpretar_secoes(dados_curso)
            for secao in secoes:
                print(f"{secao.nome}: {len(secao.concluidos)}/{len(secao.topicos)}")
                for topico in secao.concluidos:
                    print(f"  [x] {topico.nome}")
            if comando == "listar":
                return 0

            alterados, avisos = extrair_concluidos(secoes, buscar_topico, PASTA_CURSO, baixar_imagem)
            if atualizar_painel(secoes, PASTA_CURSO):
                alterados.append(Path("README.md"))
            print(f"\nArquivos alterados: {len(alterados)}")
            for caminho in alterados:
                print(f"  {caminho.as_posix()}")
            for aviso in avisos:
                print(f"AVISO: {aviso}")
            return 0
        finally:
            contexto.close()


def main() -> int:
    analisador = argparse.ArgumentParser(description="Extrai do CC50 somente os tópicos concluídos.")
    analisador.add_argument("comando", choices=("listar", "extrair"))
    analisador.add_argument("--janela", action="store_true", help="Mostra o navegador durante a leitura.")
    argumentos = analisador.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        return executar(argumentos.comando, argumentos.janela)
    except ErroExtracao as erro:
        print(f"ERRO: {erro}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
