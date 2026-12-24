# CC50 — Ciência da Computação de Harvard

> Versão brasileira do CS50 (*Computer Science 50*), oferecida pela Fundação Estudar.
> Curso complementar, estudado em paralelo à graduação. Não entra na contagem das 51 disciplinas da UNIVESP.

## 🔗 Onde estudar

| Etapa | Local |
|-------|-------|
| 1. Assistir às aulas dubladas em pt-BR | [Playlist no YouTube](https://www.youtube.com/playlist?list=PLXSX209johrU) |
| 2. Entregar as atividades | [Plataforma da Fundação Estudar](https://ead.estudar.org.br/c/cc50-o-curso-de-ciencia-da-computacao-de-harvard-no-brasil) |

## 📈 Progresso

> Painel atualizado por `tools/extrair_cc50.py`, conforme os tópicos marcados como concluídos na plataforma.

<!-- progresso -->
| Seção | Vídeo dublado | Concluídos | Status |
|---|:-:|:-:|:-:|
| [Introdução](./geral/) | — | 4/4 | 🟢 Completa |
| [Nossos Canais](./geral/) | — | 3/3 | 🟢 Completa |
| [Módulo 0: Scratch](./modulo-00-scratch/) | [Assistir](https://www.youtube.com/watch?v=GHZzYAy4NKA&list=PLXSX209johrU) | 1/4 | 🔵 Em andamento |
| Módulo 1: C | [Assistir](https://www.youtube.com/watch?v=eepzDoovmAw&list=PLXSX209johrU) | 0/9 | ⚫ Pendente |
| Módulo 2: Arrays | [Assistir](https://www.youtube.com/watch?v=vdCJU-1mB-A&list=PLXSX209johrU) | 0/8 | ⚫ Pendente |
| Módulo 3: Algoritmos | [Assistir](https://www.youtube.com/watch?v=1dV61IMUwIc&list=PLXSX209johrU) | 0/8 | ⚫ Pendente |
| Módulo 4: Memória | [Assistir](https://www.youtube.com/watch?v=DweS4KseeDE&list=PLXSX209johrU) | 0/8 | ⚫ Pendente |
| Módulo 5: Estruturas de Dados | [Assistir](https://www.youtube.com/watch?v=pttqNxchp9k&list=PLXSX209johrU) | 0/6 | ⚫ Pendente |
| Módulo 6: Python | [Assistir](https://www.youtube.com/watch?v=iIG8j9kWlIY&list=PLXSX209johrU) | 0/12 | ⚫ Pendente |
| Módulo 6.5: Inteligência Artificial | [Assistir](https://www.youtube.com/watch?v=YFzkVvjiPmM&list=PLXSX209johrU) | 0/2 | ⚫ Pendente |
| Módulo 7: SQL | [Assistir](https://www.youtube.com/watch?v=Samqz7iHwPM&list=PLXSX209johrU) | 0/7 | ⚫ Pendente |
| Módulo 8: HTML, CSS, JavaScript | [Assistir](https://www.youtube.com/watch?v=i_GmZgveqpw&list=PLXSX209johrU) | 0/6 | ⚫ Pendente |
| Módulo 9: Flask | [Assistir](https://www.youtube.com/watch?v=Uddye35TNp4&list=PLXSX209johrU) | 0/6 | ⚫ Pendente |
| Módulo 10: Ética | — | 0/4 | ⚫ Pendente |
| Encerramento do Curso | — | 0/3 | ⚫ Pendente |
<!-- /progresso -->

> **Legenda:** ⚫ Pendente | 🔵 Em andamento | 🟢 Completa

**Vídeos complementares da playlist:** [Introdução](https://www.youtube.com/watch?v=fVTtTKRuiik&list=PLXSX209johrU) e [O Fim](https://www.youtube.com/watch?v=sQBEFAwdvxc&list=PLXSX209johrU).

## 🔒 Regra de extração

Só é extraído o tópico **marcado como concluído na plataforma**. Tópicos pendentes não são abertos, e os seus títulos não são exibidos, para evitar spoiler.

```bash
uv run tools/extrair_cc50.py listar    # mostra o progresso, sem gravar nada
uv run tools/extrair_cc50.py extrair   # extrai somente o que está concluído
```

O login segue a skill [login_sessao_navegador](../../.agents/skills/login_sessao_navegador/SKILL.md), com `--projeto EngComp-CC50`.

## 📄 Créditos

Conteúdo do [CS50](https://cs50.harvard.edu/x/2021/), da Universidade Harvard, traduzido pela Fundação Estudar, sob a licença [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br). Textos convertidos para Markdown e links das aulas trocados pelos da playlist dublada.
