---
name: extrai_ava_univesp
description: Extrai disciplinas, semanas, atividades avaliativas e anexos do Ambiente Virtual de Aprendizagem (AVA) da Universidade Virtual do Estado de São Paulo (UNIVESP) para uma estrutura enxuta em Markdown via `uv` e `tools/extrair_ava.py`. Use sempre que o usuário pedir para extrair, baixar, espelhar ou sincronizar uma disciplina do AVA UNIVESP.
---

# Propósito

Esta skill padroniza a extração automatizada de disciplinas do Ambiente Virtual de Aprendizagem (AVA) da Universidade Virtual do Estado de São Paulo (UNIVESP), autenticando via Acesso Unificado (SimpleSAML) e organizando o conteúdo do Moodle em arquivos Markdown limpos e anexos locais em Portable Document Format (PDF), prontos para estudo e revisão ativa (*Active Recall*).

# Arquitetura de Saída Padrão

A extração gera uma estrutura plana, sem excesso de subdiretórios, concentrando todos os materiais de cada semana em uma única pasta:

```text
<Semestre>/<CODIGO - Nome da Disciplina>/
├── README.md                  # Índice unificado: Semana | Tema | Conteúdo | Atividade | Caderno | AVA
├── geral/
│   ├── avisos.md
│   ├── apresentacao-da-disciplina.md
│   ├── plano-de-ensino.md
│   ├── referencias-da-disciplina.md
│   ├── gabarito-das-atividades.md
│   ├── avaliacao-da-disciplina.md
│   ├── certificado.md
│   └── anexos/
├── semana-01/
│   ├── conteudo.md            # Videoaulas, links YouTube, textos-base e exercícios de apoio
│   ├── atividade.md           # Metadados, prazos e instruções da atividade (somente leitura)
│   ├── caderno.md             # Caderno autoral do estudante (preservado, nunca sobrescrito)
│   └── anexos/                # Slides e textos-base em PDF baixados de assets.univesp.br
└── semana-02/ ... semana-0N/
```

# Workflow

1. **Verificar Pré-requisitos e Credenciais (Sem Expor Segredos):**
   - Confirmar a existência do arquivo `.env` na raiz do repositório com as chaves documentadas em `.env.example` (`AVA_BASE_URL`, `AVA_LOGIN_URL`, `AVA_USUARIO`, `AVA_SENHA`, `AVA_CURSO_ALVO`).
   - Confirmar a disponibilidade do `uv` e do script oficial `tools/extrair_ava.py` (com dependências isoladas via metadados PEP 723, executável em Python 3.12+ sem sincronizar pacotes pesados do projeto principal).

2. **Executar Piloto de Validação (Quando For Uma Disciplina Nova):**
   - Rodar primeiro o modo piloto (`geral/` + `semana-01/`) para validar o layout do curso no Moodle antes de baixar todas as semanas:
     ```bash
     uv run tools/extrair_ava.py --modo piloto --curso CODIGO --saida "caminho/da/disciplina"
     ```
   - Para disciplinas já mapeadas em `MAPA_DESTINO_PADRAO` dentro de `tools/extrair_ava.py` (como `DPA005`), o parâmetro `--saida` é opcional.

3. **Expandir para Semanas Específicas ou Extração Completa:**
   - Semanas específicas:
     ```bash
     uv run tools/extrair_ava.py --modo semanas --semanas 2-8 --curso CODIGO --saida "caminho/da/disciplina"
     ```
   - Disciplina completa:
     ```bash
     uv run tools/extrair_ava.py --modo completo --curso CODIGO --saida "caminho/da/disciplina"
     ```
   - Opções adicionais suportadas pelo utilitário:
     - `--sem-anexos`: omite o download local de PDFs, mantendo apenas os links oficiais em Markdown.
     - `--incluir-foruns`: inclui os enunciados oficiais dos fóruns (omitidos por padrão para evitar ruído de interações de terceiros).

4. **Validar Qualidade dos Arquivos Gerados:**
   - Conferir o `README.md` da disciplina e amostrar `geral/` e `semana-01/conteudo.md` para garantir:
     - Acentuação UTF-8 íntegra em Português Brasileiro (pt-BR).
     - Links de YouTube convertidos corretamente a partir de `<iframe>` e tabelas de anexos sem quebra de colunas.
     - Preservação integral de arquivos `caderno.md` pré-existentes.
     - Caso o curso no Moodle possua formato de seção diferente (ex.: quinzenas ou módulos temáticos em vez de semanas), adaptar o parser em `tools/extrair_ava.py` preservando a mesma filosofia de estrutura plana.

# Restrições

- **Segurança de Credenciais:** É **estritamente proibido** ler, exibir, registrar em log ou copiar o conteúdo real de `.env` no chat ou nos arquivos gerados.
- **Somente Leitura em Atividades Avaliativas (`mod/quiz`):** O extrator deve apenas consultar a página informativa da atividade (`view.php`). É **proibido** iniciar tentativas, enviar formulários de quiz ou publicar mensagens em fóruns.
- **Preservação Autoral:** Nunca sobrescrever nem apagar arquivos `caderno.md` contendo anotações ou respostas do estudante.
- **Gerenciamento Exclusivo com `uv`:** Executar sempre via `uv run tools/extrair_ava.py`, sem utilizar `pip` ou `virtualenv` diretamente.
- **Expansão de Siglas:** Todo documento Markdown gerado deve expandir siglas na primeira ocorrência (ex.: *Ambiente Virtual de Aprendizagem (AVA)*, *Universidade Virtual do Estado de São Paulo (UNIVESP)*, *Portable Document Format (PDF)*).
- **Versionamento:** Não executar `git commit` ou `git push` sem solicitação explícita do usuário.
