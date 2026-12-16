# Q2-M2 - Como o modelo decide a próxima palavra

> **Disciplina:** COM170 - Inteligência Artificial na Prática Acadêmica e Profissional  
> **Quinzena 02:** Por dentro dos LLMs: a metacognição da alucinação  
> **Docente Responsável:** Prof. José Avelino Placca  
> **Origem:** conteúdo extraído do Ambiente Virtual de Aprendizagem (AVA) em 16/12/2026 e padronizado no formato dos demais módulos. O texto integral da leitura está em [material_base_q2_m2.md](./material_base_q2_m2.md).

> **Siglas usadas neste documento:** **IA** — Inteligência Artificial; **MP4** — formato de vídeo MPEG-4 Part 14.

---

## 🧭 1. Visão Geral do Módulo 2

Peça três vezes a mesma coisa a uma IA e você recebe três respostas diferentes. Nenhuma delas estava guardada em lugar nenhum: o texto é montado palavra por palavra, no instante em que aparece na tela. A pergunta deste módulo é como o modelo escolhe cada uma dessas palavras.

Duas peças respondem quase tudo. A primeira é o mecanismo de atenção, o jeito que o modelo tem de pesar quais palavras da sua frase importam mais para decidir a seguinte. A segunda é a temperatura, um ajuste que regula o quanto ele fica preso à opção mais provável ou se permite variar. Temperatura baixa produz texto previsível e repetitivo. Temperatura alta produz texto criativo e instável. O mesmo pedido, dois resultados bem distintos.

Nas atividades você mexe nesse ajuste e vê a resposta mudar na sua frente. E aí chega a frase que sustenta o resto da quinzena: o modelo escolhe a palavra mais provável, não a mais verdadeira. Provável e verdadeiro coincidem na maior parte do tempo, e é justamente por isso que a separação passa despercebida quando acontece.

Guarde essa ideia com cuidado. Um texto pode estar impecável na forma e errado no conteúdo, sem nada na superfície que avise. É por aí que se entra no Módulo 3.

---

## 📺 2. Videoaula e Material-Base

### 🎥 Videoaula 1: Mecanismo de atenção - como o modelo decide o que importa
* **Acesso:** [Assistir no YouTube](https://www.youtube.com/watch?v=PSnIRwliyAo)
* **Download:** [Vídeo em MP4](https://assets.univesp.br/videoaulas/download.php?disciplina=com170&video=inteligencia-artificial-na-pratica-academica-e-profissional-mecanismo-de-atencao-como-o-modelo.mp4)
* **Resumo oficial:** O modelo não trata todas as palavras do mesmo jeito: ele pesa quais são mais relevantes para decidir a próxima. A aula usa a imagem do leitor que sublinha as palavras-chave antes de responder. Sem matemática, o foco é entender que o modelo pondera o contexto.

### 🎥 Videoaula 2: Temperatura e plausibilidade estatística
* **Acesso:** [Assistir no YouTube](https://www.youtube.com/watch?v=w855eod3xBo)
* **Download:** [Vídeo em MP4](https://assets.univesp.br/videoaulas/download.php?disciplina=com170&video=inteligencia-artificial-na-pratica-academica-e-profissional-temperatura-e-plausibilidade.mp4)
* **Resumo oficial:** Temperatura é o botão que regula o quanto a resposta é previsível ou variada. A aula mostra o mesmo pedido em três temperaturas e chega ao ponto central da quinzena: o modelo escolhe a palavra mais provável, não a mais verdadeira.

### 📚 Material de Apoio Oficial
* **Apostila (Versão Acessível):** [COM170_apostila_quinzena2_M2.pdf](./COM170_apostila_quinzena2_M2.pdf) │ **Texto completo:** [material_base_q2_m2.md](./material_base_q2_m2.md)

---

## 🧩 3. Atividades do Módulo 2 no AVA

As atividades abaixo são interativas e abrem dentro do AVA. O texto completo (enunciados, alternativas e feedbacks) só aparece ao iniciar uma tentativa, por isso esta extração registra apenas a descrição pública. Anote os seus resultados no caderno da quinzena.

### 🎯 Atividade: atenção e temperatura ao vivo
* **Tipo no AVA:** `scorm` │ [Abrir atividade](https://ava.univesp.br/mod/scorm/view.php?id=218224)

Atividade Atenção e temperatura ao vivo

Mexa na temperatura e veja a resposta mudar em tempo real; caia (e escape) da armadilha do “Canadá”.

### 🎯 Atividade: temperatura e plausibilidade
* **Tipo no AVA:** `scorm` │ [Abrir atividade](https://ava.univesp.br/mod/scorm/view.php?id=218225)

Atividade Temperatura e plausibilidade

Compare os três outputs (temperatura baixa, média e alta) e marque o que muda em cada um.

### 🎯 Atividade: auditoria da coerência
* **Tipo no AVA:** `scorm` │ [Abrir atividade](https://ava.univesp.br/mod/scorm/view.php?id=218226)

Atividade Auditoria da coerência

A partir de respostas prontas, aponte onde o texto é plausível, mas está errado.
