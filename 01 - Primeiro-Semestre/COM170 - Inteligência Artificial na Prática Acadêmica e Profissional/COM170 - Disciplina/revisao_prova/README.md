# Revisão guiada para a prova de COM170

Ferramenta de revisão para a prova presencial de **COM170 — Inteligência Artificial (IA) na Prática Acadêmica e Profissional**.

## Como abrir

Dê dois cliques em [index.html](index.html). Funciona offline, sem instalar nada. O progresso fica salvo no navegador.

## Como funciona

Toda quinzena segue os **mesmos 4 passos, na mesma ordem**:

1. **Mapa**: os 4 eixos da quinzena e a pergunta-guia.
2. **Cartas**: recuperação ativa. Pense na resposta antes de virar e marque "Lembrei" ou "Não lembrei".
3. **Caso**: situação para analisar (a mesma do e-book oficial), com resposta comentada.
4. **Quiz**: 6 questões no estilo da prova, com explicação de por que cada alternativa errada engana.

Depois vêm as pausas planejadas, o **simulado final** (14 questões, priorizando as que você errou) e a **folha final** ("se o enunciado diz… pense…").

Cartas não lembradas e questões erradas vão para o **caderno de reforço**.

## Fontes

- E-book oficial de revisão: [Q8_M1-E-book.pdf](../quinzena-08/Q8_M1-E-book.pdf) (base de todo o conteúdo).
- Cadernos do próprio estudo: [conteudo_q3_m2.md](../quinzena-03/conteudo_q3_m2.md) e [conteudo_q3_m3.md](../quinzena-03/conteudo_q3_m3.md) (as duas tríades de perguntas).
- Três questões da Quinzena 3 são do Ambiente Virtual de Aprendizagem (AVA), com Gabarito Oficial, e levam um selo próprio. As demais são de treino, escritas no mesmo estilo.

## Arquivos

| Arquivo | Função |
| --- | --- |
| `conteudo.js` | Mapas, cartas, casos e a folha final |
| `questoes.js` | 42 questões (6 por quinzena; a sexta é no formato de afirmações I a IV) |
| `app.js` / `style.css` / `index.html` | O aplicativo |

Para testar o aplicativo por completo, abra `index.html#selftest`. Ele usa um armazenamento separado e não altera o seu progresso.

> **Aviso sobre o simulado antigo** (`../simulado/`): nele a alternativa certa é, em média, mais que o dobro do tamanho das erradas (198 contra 87 caracteres). Treinar por ele cria o atalho "marcar a mais comprida", que não funciona na prova real. Use as questões desta pasta.
