# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Testes de ``extrair_cc50.py`` com dados fictícios, sem rede nem sessão.

**Exemplo:**

.. code-block:: bash

    uv run tools/test_extrair_cc50.py
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import extrair_cc50 as extrator


class TestePublicidade(unittest.TestCase):
    def test_remove_campanha_prep_e_preserva_material(self):
        secao = criar_secoes(criar_topico(1, "Aula 0"), nome="Módulo 0: Scratch")[0]
        corpo = (
            "Material da aula\n\n**Gostou da aula? E se você fosse assistir ao vivo?**\n\n"
            "[Prep](<https://materiais.estudarfora.org.br/curso-prep-graduacao/>)\n\nLegendas"
        )
        bloco = extrator.montar_bloco_topico(secao, secao.topicos[0], corpo)
        self.assertIn("Material da aula\n\nLegendas", bloco)
        self.assertNotIn("Gostou", bloco)
        self.assertNotIn("curso-prep", bloco)


def criar_topico(identificador: int, nome: str, concluido: object = True) -> dict:
    return {"id": identificador, "name": nome, "completed": concluido}


def criar_secoes(*topicos: dict, nome: str = "Módulo 1: C") -> list[extrator.Secao]:
    return extrator.interpretar_secoes({"course_sections": [{"id": 9, "name": nome, "lessons": list(topicos)}]})


def responder(secao: extrator.Secao, topico: extrator.Topico) -> dict:
    paragrafo = {"type": "paragraph", "content": [{"type": "text", "text": f"Texto {topico.identificador}"}]}
    return {"completed": True, "rich_text_body": {"body": {"type": "doc", "content": [paragrafo]}}}


def baixar_proibido(endereco: str) -> tuple[bytes, str]:
    raise AssertionError(f"Download inesperado: {endereco}")


class TesteTravaDeConclusao(unittest.TestCase):
    def setUp(self) -> None:
        temporaria = tempfile.TemporaryDirectory()
        self.addCleanup(temporaria.cleanup)
        self.pasta = Path(temporaria.name)

    def test_so_abre_topicos_concluidos(self) -> None:
        abertos: list[int] = []

        def buscar(secao: extrator.Secao, topico: extrator.Topico) -> dict:
            abertos.append(topico.identificador)
            return responder(secao, topico)

        secoes = criar_secoes(
            criar_topico(1, "Introdução"), criar_topico(2, "SEGREDO", False), criar_topico(3, "SEGREDO", None)
        )
        extrator.extrair_concluidos(secoes, buscar, self.pasta, baixar_proibido)
        self.assertEqual(abertos, [1])
        textos = "".join(caminho.read_text("utf-8") for caminho in self.pasta.rglob("*.md"))
        self.assertNotIn("SEGREDO", textos)

    def test_nada_concluido_nao_cria_arquivos(self) -> None:
        secoes = criar_secoes(criar_topico(1, "Introdução", False))
        self.assertEqual(extrator.extrair_concluidos(secoes, responder, self.pasta, baixar_proibido), ([], []))
        self.assertEqual(list(self.pasta.iterdir()), [])

    def test_segunda_checagem_bloqueia_topico_desmarcado(self) -> None:
        secoes = criar_secoes(criar_topico(1, "Introdução"))
        alterados, avisos = extrator.extrair_concluidos(
            secoes, lambda secao, topico: responder(secao, topico) | {"completed": False}, self.pasta, baixar_proibido
        )
        self.assertEqual(alterados, [])
        self.assertEqual(len(avisos), 1)

    def test_painel_nao_revela_titulos_pendentes(self) -> None:
        painel = extrator.montar_progresso(criar_secoes(criar_topico(1, "SEGREDO", False)), self.pasta)
        self.assertNotIn("SEGREDO", painel)
        self.assertIn("0/1", painel)

    def test_preserva_caderno_solucao_e_topico_desmarcado_depois(self) -> None:
        primeiro, segundo = criar_topico(1, "Introdução"), criar_topico(2, "Exercício 1: Mario")
        extrator.extrair_concluidos(criar_secoes(primeiro, segundo), responder, self.pasta, baixar_proibido)
        caderno = self.pasta / "modulo-01-c/caderno.md"
        solucao = self.pasta / "modulo-01-c/exercicios/01-mario/mario.c"
        caderno.write_text("meu", "utf-8")
        solucao.write_text("int main", "utf-8")
        anotacoes = criar_topico(3, "Anotações da Aula")
        extrator.extrair_concluidos(criar_secoes(primeiro | {"completed": False}, segundo, anotacoes), responder, self.pasta, baixar_proibido)
        self.assertEqual((caderno.read_text("utf-8"), solucao.read_text("utf-8")), ("meu", "int main"))
        conteudo = (self.pasta / "modulo-01-c/conteudo.md").read_text("utf-8")
        self.assertLess(conteudo.index("Texto 1"), conteudo.index("Texto 3"))

    def test_repetir_nao_altera_arquivos(self) -> None:
        secoes = criar_secoes(criar_topico(1, "Introdução"))
        extrator.extrair_concluidos(secoes, responder, self.pasta, baixar_proibido)
        self.assertEqual(extrator.extrair_concluidos(secoes, responder, self.pasta, baixar_proibido), ([], []))


class TesteOrganizacao(unittest.TestCase):
    def test_destinos(self) -> None:
        esperados = {
            "Aula 1 -  Linguagem de Programação C": "conteudo.md",
            "Instruções para os Exercícios": "exercicios/instrucoes.md",
            "Exercícios": "exercicios/instrucoes.md",
            "Exercício 2: Mario (desafio)": "exercicios/02-mario-desafio/enunciado.md",
            "Laboratório 1: Crescimento Populacional": "exercicios/laboratorio-01-crescimento-populacional/enunciado.md",
        }
        for nome, destino in esperados.items():
            secao = criar_secoes(criar_topico(1, nome))[0]
            self.assertEqual(extrator.obter_destino(secao, secao.topicos[0]).as_posix(), f"modulo-01-c/{destino}")
        self.assertEqual(
            extrator.obter_pasta_secao(criar_secoes(nome="Módulo 6.5: Inteligência Artificial")[0]).as_posix(),
            "modulo-06-5-inteligencia-artificial",
        )

    def test_video_dublado_somente_na_aula(self) -> None:
        secao = criar_secoes(criar_topico(1, "Aula 1 - C"), criar_topico(2, "Anotações da Aula de C"))[0]
        aula, anotacoes = (extrator.montar_bloco_topico(secao, topico, "") for topico in secao.topicos)
        self.assertIn("eepzDoovmAw", aula)
        self.assertNotIn("youtube", anotacoes)
        etica = criar_secoes(criar_topico(1, "Aula 10"), nome="Módulo 10: Ética")[0]
        self.assertIn("não tem vídeo dublado", extrator.montar_bloco_topico(etica, etica.topicos[0], ""))


    def test_video_de_destaque(self) -> None:
        dados = {"featured_media_embed": {"content": "https://youtu.be/original"}}
        video = extrator.obter_video_plataforma(dados)
        secao = criar_secoes(criar_topico(1, "Aula 1 - C"), criar_topico(2, "Introdução ao Módulo 1"))[0]
        aula, introducao = (extrator.montar_bloco_topico(secao, topico, "", video) for topico in secao.topicos)
        self.assertNotIn("original", aula)
        self.assertIn("original", introducao)


class TesteImagens(unittest.TestCase):
    def test_guarda_copia_local_e_avisa_falha(self) -> None:
        with tempfile.TemporaryDirectory() as temporaria:
            pasta = Path(temporaria)
            enunciado = pasta / "exercicios" / "01-mario"
            corpo = "![Imagem](<https://a/b>)"
            argumentos = (corpo, ["https://a/b"], "mario", pasta / "anexos", enunciado)
            falha = extrator.guardar_imagens(*argumentos, lambda _: (_ for _ in ()).throw(OSError("fora do ar")))
            self.assertEqual((falha[0], len(falha[1])), (corpo, 1))
            certo = extrator.guardar_imagens(*argumentos, lambda _: (b"x", "image/png"))
            self.assertEqual(certo, ("![Imagem](<../../anexos/mario-01.png>)", []))
            self.assertEqual((pasta / "anexos/mario-01.png").read_bytes(), b"x")


class TesteConversao(unittest.TestCase):
    def test_titulo_vazio_e_descartado(self) -> None:
        self.assertEqual(extrator.converter_bloco({"type": "heading"}, extrator.Conversao()), "")

    def test_formatacao(self) -> None:
        texto = {"type": "text", "text": "aqui ", "marks": [{"type": "bold"}, {"type": "link", "attrs": {"href": "https://a.b"}}]}
        item = {"type": "listItem", "content": [{"type": "paragraph", "content": [texto]}]}
        codigo = {"type": "codeBlock", "attrs": {"language": "c"}, "content": [{"type": "text", "text": "int x;"}]}
        documento = {"type": "doc", "content": [{"type": "bulletList", "content": [item]}, codigo]}
        conversao = extrator.Conversao()
        self.assertEqual(
            extrator.converter_bloco(documento, conversao), "- [**aqui**](<https://a.b>)\n\n```c\nint x;\n```"
        )
        self.assertEqual(conversao.avisos, [])

    def test_video_incorporado_por_codigo(self) -> None:
        objeto = {"url": "https://youtu.be/x", "embed_type": "video", "title": "Tutorial"}
        conversao = extrator.Conversao(objetos={"abc": objeto})
        saida = extrator.converter_bloco({"type": "embed", "attrs": {"sgid": "abc"}}, conversao)
        self.assertEqual((saida, conversao.avisos), ("▶️ [Tutorial](<https://youtu.be/x>)", []))

    def test_bloco_desconhecido_gera_aviso(self) -> None:
        conversao = extrator.Conversao()
        saida = extrator.converter_bloco({"type": "novidade", "attrs": {"sgid": "x"}}, conversao)
        self.assertIn("não convertido", saida)
        self.assertEqual(len(conversao.avisos), 1)


if __name__ == "__main__":
    unittest.main()
