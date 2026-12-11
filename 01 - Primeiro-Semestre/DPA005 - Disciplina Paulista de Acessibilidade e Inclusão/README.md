# Disciplina Paulista de Acessibilidade e Inclusão - DPA005 - Turma 001

> **Instituição:** Universidade Virtual do Estado de São Paulo (UNIVESP)
> **Código Moodle:** `DPA005-2026S2B1-T001` | **Ambiente Virtual de Aprendizagem (AVA):** [Abrir disciplina](https://ava.univesp.br/course/view.php?id=20129)
> **Última sincronização:** 09/12/2026 00:51 (modo: `completo`)

---

## Estrutura da Disciplina

- `geral/` — Avisos, apresentação, plano de ensino, referências, gabarito, avaliação da disciplina e certificado.
- `semana-01/` a `semana-08/` — Cada semana concentra `conteudo.md` (extraído do AVA), `atividade.md` (regras da atividade avaliativa), `caderno.md` (suas anotações e *Active Recall*) e `anexos/` (arquivos em Portable Document Format (PDF)).

---

## Semanas e Atividades

| Semana | Tema | Conteúdo | Atividade | Caderno | AVA |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **01** | Introdução | [Ler](semana-01/conteudo.md) | [Ver](semana-01/atividade.md) | [Estudar](semana-01/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292630) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292647) |
| **02** | Fundamentos Históricos, Legais e Conceituais da Inclusão | [Ler](semana-02/conteudo.md) | [Ver](semana-02/atividade.md) | [Estudar](semana-02/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292631) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292648) |
| **03** | Deficiência e capacitismo | [Ler](semana-03/conteudo.md) | [Ver](semana-03/atividade.md) | [Estudar](semana-03/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292632) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292649) |
| **04** | Acessibilidade | [Ler](semana-04/conteudo.md) | [Ver](semana-04/atividade.md) | [Estudar](semana-04/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292633) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292650) |
| **05** | Tecnologias Assistivas | [Ler](semana-05/conteudo.md) | [Ver](semana-05/atividade.md) | [Estudar](semana-05/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292634) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292651) |
| **06** | Desenho Universal para Aprendizagem (DUA) | [Ler](semana-06/conteudo.md) | [Ver](semana-06/atividade.md) | [Estudar](semana-06/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292635) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292652) |
| **07** | Ampliando conhecimento sobre acessibilidade e inclusão | [Ler](semana-07/conteudo.md) | [Ver](semana-07/atividade.md) | [Estudar](semana-07/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292636) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292653) |
| **08** | Revisão | [Ler](semana-08/conteudo.md) | [Ver](semana-08/atividade.md) | [Estudar](semana-08/caderno.md) | [Aula](https://ava.univesp.br/mod/page/view.php?id=292637) · [Quiz](https://ava.univesp.br/mod/quiz/view.php?id=292654) |

---

## Documentos Gerais (`geral/`)

| Documento | Arquivo Local | Link no AVA |
| :--- | :--- | :---: |
| Avisos | [geral/avisos.md](geral/avisos.md) | [Abrir](https://ava.univesp.br/mod/forum/view.php?id=292625) |
| Apresentação da disciplina | [geral/apresentacao-da-disciplina.md](geral/apresentacao-da-disciplina.md) | [Abrir](https://ava.univesp.br/mod/page/view.php?id=292626) |
| Plano de Ensino Oficial | [geral/plano-de-ensino.md](geral/plano-de-ensino.md) | — |
| Referências da disciplina | [geral/referencias-da-disciplina.md](geral/referencias-da-disciplina.md) | [Abrir](https://ava.univesp.br/mod/page/view.php?id=292627) |
| Gabarito das atividades | [geral/gabarito-das-atividades.md](geral/gabarito-das-atividades.md) | [Abrir](https://ava.univesp.br/mod/url/view.php?id=292629) |
| Avaliação da disciplina DPA001 | [geral/avaliacao-da-disciplina.md](geral/avaliacao-da-disciplina.md) | [Abrir](https://ava.univesp.br/mod/url/view.php?id=292638) |
| Certificado | [geral/certificado.md](geral/certificado.md) | [Abrir](https://ava.univesp.br/mod/coursecertificate/view.php?id=292655) |

---

## Como Atualizar via `uv`

```bash
# Extrair apenas o piloto (geral + semana-01)
uv run tools/extrair_ava.py --modo piloto

# Extrair semanas específicas (exemplo: semanas 2 a 8)
uv run tools/extrair_ava.py --modo semanas --semanas 2-8

# Extrair toda a disciplina completa
uv run tools/extrair_ava.py --modo completo
```
