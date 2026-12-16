# Q2-M1 - O que o modelo vê quando você escreve

> **Disciplina:** COM170 - Inteligência Artificial na Prática Acadêmica e Profissional  
> **Quinzena 02:** Por dentro dos LLMs: a metacognição da alucinação  
> **Docente Responsável:** Prof. José Avelino Placca  
> **Origem:** conteúdo extraído do Ambiente Virtual de Aprendizagem (AVA) em 16/12/2026 e padronizado no formato dos demais módulos. O texto integral da leitura está em [material_base_q2_m1.md](./material_base_q2_m1.md).

> **Siglas usadas neste documento:** **IA** — Inteligência Artificial; **MP4** — formato de vídeo MPEG-4 Part 14.

---

## 🧭 1. Visão Geral do Módulo 1

Digite o seu nome numa conversa com uma IA e aperte enter. Para você, aquilo é um nome. Para o modelo, deixou de ser nome no instante em que chegou: virou dois, três, às vezes cinco pedaços, e nenhum deles significa você.

Esses pedaços se chamam tokens, e são a única coisa que a máquina lê. Não existe frase inteira lá dentro. Existe uma sequência de fragmentos, e cada fragmento é convertido num conjunto de números que marca a posição dele num mapa enorme de sentidos. Palavras que aparecem em contextos parecidos ficam perto umas das outras nesse mapa. É assim que o modelo relaciona médico e hospital sem que ninguém tenha ensinado medicina a ele.

Comece pela videoaula, faça o tokenizador com o seu próprio nome, explore o mapa dos significados e feche com o mini-quiz. Não há nada para decorar aqui. Há uma coisa para ver: o que a máquina vê quando lê você.

Tudo o que vem depois, a escolha da próxima palavra e a alucinação, depende do que acontece nesta primeira tradução.

---

## 📺 2. Videoaula e Material-Base

### 🎥 Videoaula 1: Tokens: como a máquina lê o que você escreve
* **Acesso:** [Assistir no YouTube](https://www.youtube.com/watch?v=9qZB4G9seX4)
* **Download:** [Vídeo em MP4](https://assets.univesp.br/videoaulas/download.php?disciplina=com170&video=inteligencia-artificial-na-pratica-academica-e-profissional-tokens-como-a-maquina-le.mp4)
* **Resumo oficial:** Quando você digita uma frase, o modelo não lê palavras inteiras: ele quebra tudo em pedaços chamados *tokens*. A aula mostra como a máquina enxerga a sua frase, por que ela é dividida assim e o que isso muda na forma como o modelo entende você.

### 📚 Material de Apoio Oficial
* **E-book (Versão Visual):** [Q2_M1_e-book-1.pdf](./Q2_M1_e-book-1.pdf)
* **Apostila (Versão Acessível):** [COM170_apostila_quinzena2_M1.pdf](./COM170_apostila_quinzena2_M1.pdf) │ **Texto completo:** [material_base_q2_m1.md](./material_base_q2_m1.md)

---

## 🧩 3. Atividades do Módulo 1 no AVA

As atividades abaixo são interativas e abrem dentro do AVA. O texto completo (enunciados, alternativas e feedbacks) só aparece ao iniciar uma tentativa, por isso esta extração registra apenas a descrição pública. Anote os seus resultados no caderno da quinzena.

### 🎯 Atividade: tokenizador interativo
* **Tipo no AVA:** `scorm` │ [Abrir atividade](https://ava.univesp.br/mod/scorm/view.php?id=218217)

Atividade Tokenizador interativo

Cole o seu próprio nome e uma frase de 20 palavras, observe a quebra em tokens e responda a três perguntas sobre o que viu.

### 🎯 Atividade de embeddings: Mapa dos significados
* **Tipo no AVA:** `scorm` │ [Abrir atividade](https://ava.univesp.br/mod/scorm/view.php?id=218218)

Atividade de embeddings

**Mapa dos significados**

Explore como palavras próximas em sentido ficam próximas no mapa e ache o vizinho mais parecido. É aqui que os embeddings, os pontos de sentido, aparecem na prática.
