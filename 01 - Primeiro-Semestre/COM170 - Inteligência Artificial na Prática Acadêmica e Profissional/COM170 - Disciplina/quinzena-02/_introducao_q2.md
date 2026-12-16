# Quinzena 02 - Introdução e Orientações de Estudo
### Por dentro dos LLMs: a metacognição da alucinação

> **Disciplina:** COM170 - Inteligência Artificial na Prática Acadêmica e Profissional  
> **Docente Responsável:** Prof. José Avelino Placca  
> **Período da Quinzena:** De 3 a 16 de agosto de 2026  
> **Origem:** textos oficiais do Ambiente Virtual de Aprendizagem (AVA), extraídos em 16/12/2026 e padronizados.

> **Siglas usadas neste documento:** **RLHF** — Reinforcement Learning from Human Feedback (aprendizado por reforço com feedback humano); **FAQ** — Frequently Asked Questions (perguntas frequentes).

---

## 📌 1. Boas-vindas e Visão Geral da Quinzena

Quinzena 2 Por dentro dos LLMs: a metacognição da alucinação

Olá, estudante!
Boas-vindas à segunda quinzena. É bom ter você de volta para seguir com este percurso.

*[Descrição da imagem no AVA: Prof. José Avelino Placca]*

Na quinzena passada, você descobriu que a inteligência artificial (IA) não é neutra nem mágica: ela tem infraestrutura, custo e história. Agora, dê um passo adiante e abra a caixa.
Você vai observar o que acontece dentro de um modelo de linguagem no instante em que digita uma pergunta: como ele lê o que você escreveu, como decide a próxima palavra e por que, em certos momentos, responde com toda a confiança uma informação que não é verdadeira.

Não se trata de decorar termos técnicos. Trata-se de compreender o suficiente para deixar de se assustar com o erro e passar a usar a ferramenta sabendo onde ela falha. É essa mudança de olhar que a quinzena convida você a construir.

---

O que você vai aprender nesta quinzena Ao final desta quinzena, você vai conseguir:

01

Descrever o caminho da sua frase dentro do modelo: tokens, *embeddings*, atenção e temperatura.

02

Explicar a alucinação como um resultado estatístico do modelo, e não um defeito acidental.

03

Reconhecer o trabalho humano por trás dos modelos, o RLHF e o *ghost work.*

04

Identificar a voz padronizada da máquina e a diferença de qualidade entre os idiomas.

05

Aplicar um teste de verificação para nomear os erros de uma resposta de IA.

---

## 🗓️ 2. Calendário, Prazos e Operação

IA na Prática Acadêmica e Profissional

##### Instruções da Quinzena 2

De 3 a 16 de agosto de 2026

Olá, boas-vindas à segunda quinzena. O percurso é o mesmo da quinzena anterior, e é bom que seja: a partir de agora você já sabe o que esperar de cada etapa. Esta página reúne as instruções e as datas. Vale lê-la antes de começar.

1. **Estudo individual**Você percorre os quatro primeiros módulos no seu ritmo, sem dia marcado para cada um.
2. **Trabalho em grupo**Concluído o Módulo 4, você passa à etapa coletiva e discute o caso da quinzena com o seu grupo.
3. **Leitura entre colegas**Enviados os trabalhos, você lê o de um colega e devolve o que observou, e o seu grupo faz o mesmo com o de outro grupo.

Um

##### O calendário e os prazos

A Quinzena 2 **começa no dia 3 de agosto e termina no dia 16**, quando a Quinzena 3 se inicia. Dentro desse período existem dois prazos, marcados em destaque no calendário: **9 de agosto** para concluir o Módulo 4 e **15 de agosto** para enviar os trabalhos.

A leitura entre colegas é a única etapa que segue além do fim da quinzena. Ela vai até **18 de agosto**, portanto os seus dois primeiros dias já correm junto com o começo da Quinzena 3. Isso é normal e se repete a cada quinzena.

9 de agosto — domingo
:   **Prazo para concluir o Módulo 4.** Concluí-lo é o que abre a etapa em grupo. Quem termina antes começa antes, porque a abertura acontece no momento em que você conclui, e não numa data fixa.

10 a 15 de agosto — janela de entrega
:   **Você tem do dia 10 até o dia 15, às 23h59, para enviar os trabalhos.** São seis dias, e vale usar os primeiros: quem deixa para o sábado costuma não conseguir combinar nada com o grupo.

16 a 18 de agosto — encerra terça
:   **Período de leitura entre colegas.** Você lê o trabalho de um colega e escreve o que observou. É a única etapa que continua depois do fim da quinzena, e se encerra às 23h59 do dia 18.

Anote as datas onde você olha todos os dias

No calendário do celular, na agenda de papel, num bilhete na porta da geladeira. Quem perde prazo aqui raramente perde por não saber fazer a atividade: perde por não ter visto a data se aproximando.

Uma regra que vale para toda a disciplina: **os prazos terminam sempre às 23h59** do dia indicado.

Dois

##### Como funciona o trabalho em grupo

Vale esclarecer isso desde já, porque a expectativa mais comum é também a que menos funciona aqui.

O trabalho do grupo não é uma divisão de tarefas

A proposta não é cada integrante fazer um pedaço e alguém juntar tudo no fim. O que se pede é uma reflexão construída em conjunto: vocês conversam sobre o caso, comparam o que cada um percebeu, discordam quando for o caso e chegam juntos a uma posição. O texto que o grupo entrega precisa mostrar essa conversa, não a soma de partes escritas separadamente.

##### O tamanho do grupo não altera a atividade

A atividade foi desenhada para funcionar igualmente bem com dois ou com cinco participantes. Se alguns colegas não aparecerem, o grupo não fica em desvantagem e ninguém perde nada por isso. Trabalhem com quem está presente, e quem chegar depois entra na conversa a partir do ponto em que ela estiver.

##### Os colegas chegam em momentos diferentes

A etapa em grupo abre para cada pessoa quando ela conclui o Módulo 4, então não existe um instante em que todos entram ao mesmo tempo. Um colega aparece na terça, outro na quinta, outro no fim de semana.

Se você chegou primeiro e o espaço do grupo ainda está vazio, comece assim mesmo e deixe registrado o que você já pensou sobre o caso. Quem entrar depois encontra um ponto de partida em vez de uma página em branco. E se você foi dos últimos a chegar, leia o que já foi escrito antes de responder.

##### O representante da quinzena

O grupo escolhe uma pessoa para representá-lo a cada quinzena, e o papel gira entre os integrantes. Combinem isso logo no início, para não deixar a escolha para as últimas horas.

A função dele se concentra em dois movimentos dentro do ambiente. **Apenas o representante envia o trabalho do grupo**, e **apenas ele recebe o trabalho de outro grupo** para leitura, que então traz de volta para todos lerem juntos. Isso é uma característica da ferramenta, não uma concentração de responsabilidade: o trabalho continua sendo de todos.

A entrega vale para todos que participaram

Ainda que um único nome apareça no envio, **a entrega é registrada para todos os integrantes que participaram da construção do trabalho**. O mesmo vale para a leitura do trabalho do outro grupo: o representante é quem tem acesso pelo ambiente, mas a leitura e os comentários são de vocês, e a participação de cada um conta.

Se você não é o representante e o ambiente indicar que você não fez o envio, pode desconsiderar esse aviso. É o comportamento normal do sistema quando a entrega é feita por uma pessoa em nome do grupo.

Três

##### O que você entrega

São dois envios, com o mesmo prazo e a mesma janela. Eles acontecem em paralelo, e não um depois do outro.

Individual

**O seu trabalho**

Você registra a sua análise no template individual e envia no Laboratório de Revisão do Módulo 6.

Do grupo

**O trabalho do grupo**

Depois da conversa entre vocês, o grupo preenche o template do grupo e o representante o envia no Laboratório de Revisão do Módulo 7.

Os dois podem ser enviados a qualquer momento entre **10 e 15 de agosto, até as 23h59**.

Sobre a leitura entre colegas

Entre 16 e 18 de agosto você lê o trabalho de um colega e escreve o que observou, e o seu grupo faz o mesmo com o trabalho de outro grupo. Ler o trabalho alheio com atenção costuma ensinar tanto quanto escrever o próprio, porque é ali que você reconhece critérios que vai querer aplicar no seu.

O que você escreve nessa etapa entra na sua participação. E o que um colega escreve sobre o seu trabalho é uma observação para você considerar, não uma nota, e não vai para o seu histórico.

Quatro

##### Orientações práticas

**Finalize cada atividade até o fim**

O registro de conclusão depende do último passo. Nas atividades, vá até a tela final e confirme a conclusão; nos questionários, use o botão de envio. Fechar a janela antes disso deixa a atividade sem registro, mesmo que você tenha respondido tudo.

**A etapa em grupo depende do Módulo 4 inteiro**

Ela abre quando todos os itens do módulo estão concluídos, não apenas alguns. Se a etapa não aparecer para você, abra o Módulo 4 e verifique se algum item ficou sem a marca de concluído.

**Onde buscar apoio**

Dúvidas sobre as atividades, o grupo ou os prazos são com o seu facilitador, no espaço do seu grupo. Questões de matrícula, acesso ao ambiente ou senha são com o seu polo.

Outras perguntas frequentes estão respondidas no FAQ da disciplina.

Bom trabalho nesta quinzena.

---

## 🧭 3. Orientação de Estudo

Como esta quinzena caminha

Esta quinzena tem quatro módulos individuais que abrem em sequência. Você termina um, o próximo aparece. O ritmo é seu: não há dia certo para cada módulo. É você quem organiza o seu tempo dentro da quinzena.

O prazo do Módulo 4  Há uma data que você precisa guardar: o Módulo 4 tem de ser concluído até domingo, **9 de agosto, às 23h59.** Essa é a hora final. Depois dela, a fase em grupo não abre mais para quem ficou para trás, então não deixe o Módulo 4 para a última hora.

Você não precisa esperar o domingo  O prazo é o limite, não o horário de largada. Assim que você concluir o Módulo 4, os Módulos 5, 6 e 7, a fase em grupo, destravam na hora, no mesmo instante. Quem termina antes, começa antes. Só quem deixa para depois é que esbarra no prazo de domingo.

Sobre os pontos de experiência (XP)   Cada atividade vale pontos de experiência. **Os XP não entram na sua nota:** eles acompanham o seu percurso e mostram o quanto você já avançou. O que abre a fase em grupo é concluir o Módulo 4, não um número de pontos.

O que conta para a nota   A nota da quinzena não mede acerto de conteúdo, isso fica para a prova presencial. Ela mede a sua participação ao longo do caminho: as entregas dos módulos, a sua parte no trabalho do grupo e a revisão que você faz do trabalho de outro grupo no Laboratório de Revisão.

---

## 💬 4. Fóruns da Quinzena

* [Q2 - Fórum geral](https://ava.univesp.br/mod/forum/view.php?id=218212)
