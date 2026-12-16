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
"""Testes das funções puras de ``extrair_ava_quinzenas.py`` (sem acesso à rede).

**Exemplo:**

.. code-block:: bash

    uv run tools/test_extrair_ava_quinzenas.py
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from bs4 import BeautifulSoup  # noqa: E402

import extrair_ava  # noqa: E402,F401  (registra o módulo antes do import abaixo)
from extrair_ava import ModuloCurso, SecaoCurso  # noqa: E402
from extrair_ava import sanitizar_html_para_markdown  # noqa: E402
from extrair_ava_quinzenas import (  # noqa: E402
    ExtratorQuinzenasAva,
    converter_blocos_em_paragrafos,
    limpar_paginas_pdf,
    mapear_quinzenas,
    montar_bloco_videoaula,
    montar_legenda_siglas,
    preparar_html_hospedado,
    texto_pdf_suspeito,
)


def _secao(numero: int, titulo: str, *nomes: str) -> SecaoCurso:
    modulos = [
        ModuloCurso(identificador=numero * 100 + i, tipo="page", nome=nome, url=f"https://x/{i}")
        for i, nome in enumerate(nomes)
    ]
    return SecaoCurso(numero=numero, identificador=numero, titulo=titulo, url=None, modulos=modulos)


def testar_mapeamento_de_quinzenas() -> None:
    secoes = [
        _secao(1, "Quinzena 1", "Q1 - Introdução"),
        _secao(2, "Quinzena 8", "Q8 - Datas", "Q8 - Introdução"),
        _secao(3, "Q8 Revisão para a prova", "Q8 - Videoaula"),
        _secao(4, "Q7 Módulo 1", "Q7 M1 - Texto"),
        _secao(5, "Módulo 2", "M2 - Como a IA aprende"),
        _secao(6, "Semana 1", "S1 - Início"),
    ]
    mapa = mapear_quinzenas(secoes)
    assert set(mapa) == {1, 7, 8}, mapa.keys()
    assert [m.nome for m in mapa[8].modulos_topo] == ["Q8 - Datas", "Q8 - Introdução"]
    assert mapa[8].modulos_extras[0][0] == "Q8 Revisão para a prova"
    assert 1 in mapa[7].modulos_por_numero
    # Módulos sem prefixo pertencem à Quinzena 1.
    assert 2 in mapa[1].modulos_por_numero


def testar_limpeza_de_pdf() -> None:
    paginas = [
        "## **TÍTULO DA CAPA**\n\n**01**",
        "QUINZENA 5  | **IA NA PRÁTICA** MÓDULO 1 | TEMA\n\n### **1. SEÇÃO**\n\n"
        + ("Texto corrido da página dois. " * 20)
        + "\n\n**3**",
        "QUINZENA 5  | **IA NA PRÁTICA** MÓDULO 1 | TEMA\n\n"
        + ("Texto corrido da página três. " * 20)
        + "\n\n<!-- Start of picture text -->Passo A<br>Passo B<br><!-- End of picture text -->\n\n**4**",
        "QUINZENA 5  | **IA NA PRÁTICA** MÓDULO 1 | TEMA\n\n" + ("Fim do texto. " * 20) + "\n\n**5**",
    ]
    limpo = limpar_paginas_pdf(paginas)
    assert "QUINZENA 5" not in limpo, "cabeçalho repetido deveria sair"
    assert "TÍTULO DA CAPA" not in limpo, "capa sem texto corrido deveria sair"
    assert "**3**" not in limpo and "**4**" not in limpo, "números de página deveriam sair"
    assert "## 1. SEÇÃO" in limpo, "negrito dentro de título deveria sair"
    assert "> Passo A" in limpo and "> Passo B" in limpo, "texto de figura vira citação"
    assert "<!--" not in limpo and "<br" not in limpo


def testar_juncao_de_paragrafo_entre_paginas() -> None:
    corpo = "Texto corrido da primeira página sem ponto final aqui no fim e que continua " * 4
    paginas = [
        "### **SEÇÃO**\n\n" + corpo + "se",
        "um avaliador humano conclui a frase. " + ("Mais texto corrido da segunda página. " * 8),
        "Nova página que começa com maiúscula e é outro parágrafo. " * 6,
    ]
    limpo = limpar_paginas_pdf(paginas)
    assert "continua se um avaliador humano" in limpo, "parágrafo partido deveria ser unido"
    assert "\n\nNova página" in limpo, "página iniciada em maiúscula continua parágrafo novo"


def testar_bloco_de_videoaula() -> None:
    html = """
    <div class="text-block"><h2><strong>Videoaula:</strong> Revisão</h2>
    <div class="video-container"><iframe src="https://www.youtube.com/embed/AAAAAAAAAAA"></iframe></div>
    <div class="video-download-row">
      <a class="video-download-btn-play" href="https://youtu.be/BBBBBBBBBBB">Vídeo sem libras</a>
      <a class="video-download-btn" href="https://assets.univesp.br/x/slides.pdf">Slides de Apoio</a>
      <a class="video-download-btn" href="https://assets.univesp.br/videoaulas/download.php?video=a.mp4">Download</a>
    </div><div class="video-caption"><p>Legenda   do vídeo.</p></div></div>
    """
    sopa = BeautifulSoup(html, "lxml")
    bloco = montar_bloco_videoaula(sopa, "https://assets.univesp.br/p.html", sopa)
    assert bloco is not None
    texto = bloco.get_text("\n", strip=True)
    assert "versão com Libras" in texto and "versão sem Libras" in texto
    assert "Slides de apoio (PDF)" in texto and "Download do vídeo (MP4)" in texto
    destinos = {a.get_text(strip=True): a["href"] for a in bloco.find_all("a")}
    assert destinos["Slides de apoio (PDF)"].endswith("slides.pdf")
    assert destinos["Download do vídeo (MP4)"].endswith("a.mp4")
    assert destinos["▶ Assistir no YouTube (versão com Libras)"].endswith("v=AAAAAAAAAAA")
    assert "Legenda do vídeo." in texto

    sem_variacao = BeautifulSoup(
        '<div class="video-container"><iframe src="https://www.youtube.com/embed/CCCCCCCCCCC"></iframe></div>',
        "lxml",
    )
    bloco_live = montar_bloco_videoaula(sem_variacao, "https://assets.univesp.br/live.html", sem_variacao)
    assert bloco_live is not None and "com Libras" not in bloco_live.get_text()
    assert montar_bloco_videoaula(BeautifulSoup("<p>sem vídeo</p>", "lxml"), "https://x", BeautifulSoup("", "lxml")) is None


def testar_datas_em_lista_de_definicao() -> None:
    sopa = BeautifulSoup(
        "<main><dl><dt><span>27 de outubro</span><span>terça</span></dt><dd>Fim.</dd></dl>"
        '<table class="cal"><tr><td>1</td></tr></table></main>',
        "lxml",
    )
    principal = preparar_html_hospedado(sopa)
    texto = principal.get_text(" ", strip=True)
    assert "27 de outubro — terça" in texto
    misto = BeautifulSoup("<main><dl><dt>20 de setembro<small>domingo</small></dt></dl></main>", "lxml")
    assert "20 de setembro — domingo" in preparar_html_hospedado(misto).get_text(" ", strip=True)
    assert principal.select_one("table.cal") is None


def testar_identificacao_de_apostila() -> None:
    ident = ExtratorQuinzenasAva._identificar_apostila
    assert ident("COM170_apostila_quinzena5_M1.pdf", None, None) == (5, 1)
    assert ident("q2_m3_apostila.pdf", 2, 3) == (2, 3)
    assert ident("Q3-M4-apostila.pdf", 9, 9) == (3, 4), "o nome do arquivo prevalece sobre o contexto"
    assert ident("apostila.pdf", 6, 2) == (6, 2), "sem números no nome, usa o contexto"
    assert ident("Q5_M1-E-book.pdf", 5, 1) is None, "e-book visual não é apostila"
    assert ident("apostila.pdf", None, None) is None


def testar_blocos_div_viram_paragrafos() -> None:
    sopa = BeautifulSoup(
        "<div><div>Título do módulo</div><div>Primeiro parágrafo.</div>"
        "<div><ul><li>item</li></ul></div></div>",
        "lxml",
    )
    raiz = sopa.body
    converter_blocos_em_paragrafos(raiz)
    markdown = sanitizar_html_para_markdown(raiz, "https://ava.univesp.br")
    assert "Título do módulo\n\nPrimeiro parágrafo." in markdown, markdown
    assert "- item" in markdown


def testar_deteccao_de_texto_sobreposto() -> None:
    assert texto_pdf_suspeito("A IAA sabeabebee ~~t~~ ~~i~~ ~~v~~ " * 5) is True
    assert texto_pdf_suspeito("Texto normal de apostila, com ~~um~~ único risco.") is False


def testar_legenda_de_siglas() -> None:
    legenda = montar_legenda_siglas("O AVA usa PDF e IA.")
    assert "AVA" in legenda and "PDF" in legenda and "IA" in legenda
    expandido = montar_legenda_siglas("Ambiente Virtual de Aprendizagem (AVA) e mais AVA.")
    assert expandido == "", expandido
    assert montar_legenda_siglas("Sem siglas aqui.") == ""


if __name__ == "__main__":
    testes = [valor for nome, valor in sorted(globals().items()) if nome.startswith("testar_")]
    for teste in testes:
        teste()
        print(f"ok  {teste.__name__}")
    print(f"{len(testes)} testes passaram.")
