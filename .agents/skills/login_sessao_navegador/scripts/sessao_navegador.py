# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright>=1.51"]
# ///
"""Reaproveita, em automações, uma sessão aberta manualmente pelo dono da conta.

O login acontece em um navegador comum, fora do controle da automação. O perfil fica em
uma pasta dedicada, fora de qualquer repositório, porque equivale a uma credencial.

Exemplo:
    uv run sessao_navegador.py abrir  --projeto meu-projeto --url https://site/login
    uv run sessao_navegador.py testar --projeto meu-projeto --url https://site/area --texto "Minha conta"
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

from playwright.sync_api import Error as ErroPlaywright
from playwright.sync_api import TimeoutError as TempoEsgotado
from playwright.sync_api import sync_playwright

SAIDA_SESSAO_VALIDA = 0
SAIDA_SESSAO_INVALIDA = 3
SAIDA_VERIFICACAO_HUMANA = 4
SAIDA_PERFIL_INDISPONIVEL = 5
SAIDA_FALHA_NAVEGACAO = 6
TEMPO_LIMITE_MILISSEGUNDOS = 20_000
TITULOS_VERIFICACAO_HUMANA = ("just a moment", "um momento", "attention required")


def obter_pasta_perfil(projeto: str) -> Path:
    raiz = Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".local" / "share")
    pasta = (raiz / projeto / "perfil-navegador").resolve()
    if any((ancestral / ".git").exists() for ancestral in (pasta, *pasta.parents)):
        raise SystemExit(f"Recusado: o perfil ficaria dentro de um repositório Git ({pasta}).")
    return pasta


def localizar_edge() -> str:
    candidatos = [
        Path(os.environ[variavel]) / "Microsoft/Edge/Application/msedge.exe"
        for variavel in ("ProgramFiles(x86)", "ProgramFiles")
        if variavel in os.environ
    ]
    for candidato in candidatos:
        if candidato.exists():
            return str(candidato)
    executavel = shutil.which("msedge") or shutil.which("microsoft-edge")
    if executavel is None:
        raise SystemExit("Microsoft Edge não encontrado.")
    return executavel


def perfil_em_uso(pasta_perfil: Path) -> bool:
    return any(os.path.lexists(pasta_perfil / trava) for trava in ("lockfile", "SingletonLock"))


def abrir_navegador(pasta_perfil: Path, url: str) -> int:
    pasta_perfil.mkdir(parents=True, exist_ok=True)
    subprocess.Popen(
        [
            localizar_edge(),
            f"--user-data-dir={pasta_perfil}",
            "--no-first-run",
            "--no-default-browser-check",
            "--new-window",
            url,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Janela aberta. Faça o login, feche a janela e rode 'testar'.\nPerfil: {pasta_perfil}")
    return SAIDA_SESSAO_VALIDA


def testar_sessao(pasta_perfil: Path, url: str, texto_esperado: str, janela_visivel: bool) -> int:
    if not pasta_perfil.exists():
        print("Perfil inexistente. Rode 'abrir' primeiro.")
        return SAIDA_PERFIL_INDISPONIVEL
    if perfil_em_uso(pasta_perfil):
        print("Perfil em uso. Feche a janela do login e tente de novo.")
        return SAIDA_PERFIL_INDISPONIVEL

    with sync_playwright() as playwright:
        contexto = playwright.chromium.launch_persistent_context(
            str(pasta_perfil), channel="msedge", headless=not janela_visivel
        )
        try:
            pagina = contexto.pages[0] if contexto.pages else contexto.new_page()
            pagina.goto(url, wait_until="domcontentloaded", timeout=TEMPO_LIMITE_MILISSEGUNDOS)
            try:
                texto_visivel = pagina.get_by_text(texto_esperado).filter(visible=True).first
                texto_visivel.wait_for(timeout=TEMPO_LIMITE_MILISSEGUNDOS)
            except TempoEsgotado:
                titulo = pagina.title().lower()
                if any(trecho in titulo for trecho in TITULOS_VERIFICACAO_HUMANA):
                    print("O site pediu verificação humana. Pare e avise o dono da conta.")
                    return SAIDA_VERIFICACAO_HUMANA
                print(f"Texto esperado ausente. Endereço final: {pagina.url.split('?')[0]}")
                return SAIDA_SESSAO_INVALIDA
            print("Sessão válida.")
            return SAIDA_SESSAO_VALIDA
        except ErroPlaywright as erro:
            print(f"Falha ao abrir a página: {erro.message.splitlines()[0]}")
            return SAIDA_FALHA_NAVEGACAO
        finally:
            contexto.close()


def main() -> int:
    analisador = argparse.ArgumentParser(description="Sessão manual reaproveitada por automações.")
    comandos = analisador.add_subparsers(dest="comando", required=True)
    for nome in ("abrir", "testar"):
        comando = comandos.add_parser(nome)
        comando.add_argument("--projeto", required=True, help="Nome da pasta do perfil.")
        comando.add_argument("--url", required=True)
        if nome == "testar":
            comando.add_argument("--texto", required=True, help="Texto que só aparece com login ativo.")
            comando.add_argument("--janela", action="store_true", help="Mostra o navegador durante o teste.")
    argumentos = analisador.parse_args()

    pasta_perfil = obter_pasta_perfil(argumentos.projeto)
    if argumentos.comando == "abrir":
        return abrir_navegador(pasta_perfil, argumentos.url)
    return testar_sessao(pasta_perfil, argumentos.url, argumentos.texto, argumentos.janela)


if __name__ == "__main__":
    sys.exit(main())
