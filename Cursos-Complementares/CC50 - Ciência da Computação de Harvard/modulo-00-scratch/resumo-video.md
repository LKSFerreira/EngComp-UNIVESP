# Aula 0 — Do interruptor ao programa em Scratch

[Caderno pessoal](./caderno.md) · [Página da aula e vídeo](./conteudo.md) · [Exercícios](./exercicios/instrucoes.md)

**Como o computador distingue uma mensagem de uma cor se as duas chegam como zeros e uns?** David Malan usa os mesmos três números para mostrar que a resposta depende da regra de interpretação. Depois, muda a pergunta. Uma vez que sabemos representar os dados, como fazemos o computador resolver um problema com eles?

## Onde retomar

Cada bloco termina com uma pergunta. Tente respondê-la sem olhar e use o caderno para marcar a próxima seção. Os tempos indicam onde procurar a demonstração na transcrição.

| Bloco | Trecho | O que você vai conseguir fazer |
| --- | --- | --- |
| 1 | 00:00–21:33 | Ler um painel de lâmpadas como um número |
| 2 | 21:33–42:36 | Interpretar os mesmos bytes como texto e cor |
| 3 | 42:36–59:46 | Buscar um nome e explicar por que a busca termina |
| 4 | 59:46–1:14:39 | Corrigir uma saudação e simplificar uma repetição |
| 5 | 1:14:39–1:30:57 | Controlar movimento, memória e comunicação entre personagens |
| 6 | 1:30:57–1:39:31 | Criar um bloco reutilizável e dividir um projeto em etapas |

Os exemplos de palco e os programas descritos vêm da aula. As contas complementares, os testes e os exercícios foram elaborados para estudo. Os blocos do Scratch estão escritos em pseudocódigo para que você possa acompanhar a execução no papel.

## 1. Como três lâmpadas conseguem representar sete?

### 03:06 · Resolver um problema

Malan conta que estudava governo quando decidiu experimentar computação. Para dar uma medida do progresso esperado, compara dois projetos do curso. No início, o aluno imprime uma pirâmide com caracteres. Mais adiante, constrói uma aplicação que consulta cotações e permite negociar ações com dinheiro fictício. O critério que ele propõe é comparar o que cada pessoa consegue fazer no fim com seu próprio ponto de partida.

Às 05:34, ele chama de **caixa-preta** a parte que ainda precisamos explicar entre a entrada e a saída. Podemos começar descrevendo o comportamento desejado sem conhecer todos os detalhes internos.

| Problema | Entrada | Processamento | Saída |
| --- | --- | --- | --- |
| Contar presenças | Pessoas presentes | Registrar uma unidade por pessoa | Total |
| Procurar um contato | Lista ordenada e nome | Comparar nomes e reduzir a busca | Número ou aviso de ausência |
| Cumprimentar alguém | Nome digitado | Juntar a saudação ao nome | Frase no balão do personagem |

O primeiro problema já exige uma decisão. Como registrar a quantidade de pessoas?

### 06:43 · Da contagem com os dedos ao bit

Na **notação unária**, cada dedo levantado representa uma pessoa. Com três dedos, há quatro totais possíveis, de zero a três. Tanto faz qual dedo está levantado quando queremos indicar uma pessoa.

Agora imagine três lâmpadas. Se contarmos apenas as acesas, temos a mesma limitação. Mas uma lâmpada acesa à esquerda pode significar algo diferente de uma acesa à direita. A posição passa a carregar informação.

Um **dígito binário**, ou *bit*, admite dois valores. Na demonstração, apagada representa 0 e acesa representa 1. Nos circuitos digitais, transistores funcionam como interruptores eletrônicos que permitem construir circuitos com dois estados lógicos distinguíveis.

### 15:38 · De onde vêm os pesos das posições?

No número decimal 123, o algarismo 2 vale vinte porque ocupa a casa das dezenas. A partir da direita, cada casa vale dez vezes a anterior.

```text
123 em base dez = 1 × 100 + 2 × 10 + 3 × 1
                = 1 × 10² + 2 × 10¹ + 3 × 10⁰
```

A mesma regra vale na base dois. A casa da direita continua valendo 1. As seguintes passam a valer 2, 4, 8, 16 e assim por diante. Um bit 1 inclui o peso da coluna na soma. Um bit 0 o deixa de fora.

| Peso 4 | Peso 2 | Peso 1 | Soma | Decimal |
| ---: | ---: | ---: | --- | ---: |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 2 | 2 |
| 0 | 1 | 1 | 2 + 1 | 3 |
| 1 | 0 | 0 | 4 | 4 |
| 1 | 0 | 1 | 4 + 1 | 5 |
| 1 | 1 | 0 | 4 + 2 | 6 |
| 1 | 1 | 1 | 4 + 2 + 1 | 7 |

Observe a passagem de `011` para `100`. Ao somar uma unidade, esgotamos as combinações das duas últimas casas. Abrimos a coluna de peso 4, assim como abrimos a casa das centenas ao passar de 99 para 100 em decimal.

**Por que parte da turma respondeu oito?** Cada lâmpada pode estar em dois estados. Há 2 × 2 × 2 = 8 padrões. Um deles já representa o zero. Para inteiros sem sinal, com *n* bits temos **2ⁿ padrões** e o **maior valor é 2ⁿ − 1**.

### 20:33 · O desafio das luzes do palco

Malan exibe `110010`. Para descobrir o valor, escreva os pesos da direita para a esquerda, começando em 1.

| Peso | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bit | 1 | 1 | 0 | 0 | 1 | 0 |
| Contribuição | 32 | 16 | 0 | 0 | 2 | 0 |

Somando as contribuições, obtemos **32 + 16 + 2 = 50**.

**Caminho inverso para conferir a conta**

1. O maior peso que cabe em 50 é 32. Marque 1 e subtraia 32. Restam 18.
2. O peso 16 cabe em 18. Marque 1. Restam 2.
3. Os pesos 8 e 4 são maiores que 2. Marque 0 nas duas posições.
4. O peso 2 consome o restante. Marque 1 e depois 0 na casa das unidades.

Lendo na ordem, recuperamos `110010`. Para escrever o mesmo valor em um **byte**, grupo de oito bits, completamos à esquerda com zeros e obtemos `00110010`.

> **Pausa 1** — Com quatro lâmpadas, qual é o maior inteiro sem sinal? Como você acenderia as lâmpadas para representar 13?

## 2. Como os mesmos bytes viram texto, imagem e som?

### 21:33 · Um acordo para representar letras

A turma sugere numerar as letras. A ideia funciona desde que quem escreve e quem lê usem a mesma tabela. No Código Padrão Americano para Intercâmbio de Informações, do inglês *American Standard Code for Information Interchange* (ASCII), a letra maiúscula A corresponde a 65, B a 66 e C a 67.

O valor 65 é 64 + 1. Em oito posições, fica `01000001`. Esse byte pode representar o inteiro 65 ou o caractere A. Já o **texto** `65` contém dois caracteres, o algarismo 6 e o algarismo 5. Essa distinção explica por que juntar os textos `6` e `5` produz `65`, enquanto somar os números 6 e 5 produz 11.

### 24:53 · Decodificando a mensagem do professor

| Byte recebido | Pesos ativos | Valor decimal | Caractere ASCII |
| --- | --- | ---: | --- |
| `01001000` | 64 + 8 | 72 | H |
| `01001001` | 64 + 8 + 1 | 73 | I |
| `00100001` | 32 + 1 | 33 | ! |

A mensagem é **HI!**. Cada caractere ocupa um byte nesta representação. O conteúdo ocupa 3 × 8 = 24 bits. As 64 lâmpadas do palco comportariam oito caracteres seguindo essa convenção.

O ASCII original usa **7 bits**, portanto define 128 códigos. Guardar cada código em um byte com zero à esquerda mantém o mesmo valor. A capacidade de um byte é maior, com 256 combinações de 0 a 255. Essa distinção explica os dois números que aparecem na aula.

### 30:41 · Por que precisamos de Unicode?

Experimente escrever *ação* com a tabela ASCII original. Faltam o ç e o ã. Mesmo uma tabela inteira de 256 posições seria pequena para reunir os caracteres de numerosos sistemas de escrita e os emojis.

O padrão **Unicode** atribui identificadores numéricos chamados pontos de código. O rosto com lágrimas de alegria 😂 tem o ponto de código decimal 128.514. Para entender o percurso da mensagem, separe três operações.

1. **Identificar** qual caractere foi escolhido.
2. **Codificar** esse identificador em uma sequência de bytes segundo uma convenção.
3. **Exibir** o desenho correspondente na tela do destinatário.

Isso explica como dois aparelhos podem receber o mesmo caractere e mostrar desenhos ligeiramente diferentes. O destinatário pode usar seu próprio desenho para exibi-lo.

### 34:05 · A segunda leitura de 72, 73, 33

No modelo de cores vermelho, verde e azul, do inglês *red, green, blue* (RGB), um ponto da imagem pode ser descrito pela intensidade de três componentes de luz. Usando oito bits por componente, cada intensidade varia de 0 a 255.

| Vermelho | Verde | Azul | Resultado |
| ---: | ---: | ---: | --- |
| 0 | 0 | 0 | Preto |
| 255 | 0 | 0 | Vermelho |
| 255 | 255 | 0 | Amarelo intenso |
| 255 | 255 | 255 | Branco |
| 72 | 73 | 33 | Tom escuro de verde-oliva |

Na demonstração, Malan associa o último exemplo ao amarelo do emoji. Pelos valores, vermelho e verde estão próximos, com menos azul e pouca intensidade geral. Por isso a mistura é escura. Os mesmos 24 bits que antes formavam três caracteres agora descrevem **um único pixel**, um ponto da imagem.

### 36:24 · Do pixel ao vídeo

Ao ampliar a imagem do emoji, aparecem quadradinhos de cores diferentes. A **resolução** indica quantas colunas e linhas de pixels compõem a imagem. Podemos estimar quanto espaço os dados de cor ocupam antes da compressão.

**Exemplo complementar.** Imagine uma imagem de 800 × 600 pixels com três bytes por pixel.

- Uma linha contém 800 pixels e ocupa 800 × 3 = 2.400 bytes.
- As 600 linhas ocupam 600 × 2.400 = 1.440.000 bytes.
- Se dobrarmos a largura e a altura, teremos quatro vezes mais pixels. Os dados de cor ocuparão 5.760.000 bytes.

Às 39:01, a turma propõe alterar rapidamente as cores dos pixels. Malan mostra um livrinho de animação. Cada folha tem um desenho ligeiramente diferente. Ao folhear depressa, percebemos movimento. Cada imagem da sequência é um **quadro**.

Se mostrarmos 30 quadros por segundo no tamanho do primeiro exemplo, os dados brutos de cor somarão 43.200.000 bytes por segundo. Esse cálculo desconsidera som, compressão e informações do formato. Mais tarde, o gato do Scratch reproduz o princípio do livrinho ao alternar duas poses.

### 40:00 · Como registrar música e interpretar arquivos

Malan propõe representar uma execução musical como uma sequência de instruções. Um número identifica a nota e outro indica por quanto tempo ela deve soar. Se alterarmos apenas a duração, a nota permanece a mesma, mas muda o tempo que a ouvimos. Esse modelo descreve o que tocar. Uma gravação da voz, como a que ele faz no Scratch, guarda informação sonora de outra natureza.

Um **formato de arquivo** estabelece regras para interpretar os bytes. A extensão ajuda a identificar o formato esperado. Renomear um arquivo de texto com a extensão de uma imagem não reorganiza os bytes nem cria as informações que o leitor de imagens espera encontrar.

> **Pausa 2** — Se você receber apenas os números 72, 73 e 33, o que ainda precisa saber para decidir se deve mostrar uma palavra ou pintar um ponto?

## 3. Como encontrar David em uma lista telefônica?

### 42:36 · Correção, precisão e eficiência

Um **algoritmo** é uma sequência de instruções para resolver um problema. Uma receita pode deixar detalhes a critério de quem cozinha. Ao programar, precisamos transformar expressões como “procure perto do começo” em operações que a máquina consiga executar.

Malan supõe uma lista em ordem alfabética pelo primeiro nome e procura David. Vamos comparar três estratégias com o mesmo objetivo.

**Uma página de cada vez.** Leia cada página até encontrar David ou acabar a lista. Mesmo que os nomes estejam fora de ordem, examinar todas as páginas permite concluir que o nome está ausente. No pior caso, uma lista de *n* páginas exige examinar as *n* páginas.

**Duas páginas de cada vez.** Leia as páginas 2, 4, 6 e assim por diante. Suponha que a página 2 termine em Clara, a 3 contenha David e a 4 comece em Eduardo. O algoritmo salta justamente a página desejada. Encontramos um *bug*, um erro que produz uma resposta incorreta para uma entrada válida.

A turma propõe usar a ordenação. Se chegamos a Eduardo, já passamos da posição possível de David. Precisamos examinar a página 3 antes de concluir que ele está ausente. Também precisamos tratar uma última página ímpar que tenha ficado sem exame.

**Dividir ao meio.** Abra na seção M. David viria antes, então descarte toda a parte posterior. Abra a metade restante na seção G. David ainda viria antes. Ao cair na seção C, a direção muda. David deve estar depois de C, mas continua antes de G. Cada decisão conserva os limites aprendidos nas etapas anteriores.

### 49:15 · Quanto trabalho economizamos?

Na **busca binária**, uma comparação permite eliminar aproximadamente metade das possibilidades restantes. A sequência abaixo conta divisões de um conjunto de páginas até sobrar uma.

```text
1.024 → 512 → 256 → 128 → 64 → 32 → 16 → 8 → 4 → 2 → 1
```

São dez divisões porque 2¹⁰ = 1.024. O logaritmo na base dois responde à pergunta “a qual expoente preciso elevar 2 para obter 1.024?”. Aqui, log₂(1.024) = 10. Ainda pode ser necessário conferir a página final.

| Estratégia | 1.024 páginas | 2.048 páginas | Crescimento |
| --- | ---: | ---: | --- |
| Uma por vez | Até 1.024 exames | Até 2.048 exames | Linear |
| Duas por vez | Cerca de 512 saltos | Cerca de 1.024 saltos | Linear, mais a correção necessária |
| Metade por vez | 10 divisões | 11 divisões | Logarítmico |

No gráfico da aula, o eixo horizontal mede o tamanho da lista e o vertical representa o trabalho. As duas primeiras retas têm inclinações diferentes, mas dobrar o tamanho da lista dobra aproximadamente o trabalho nas duas. Na terceira estratégia, a primeira divisão da lista maior já nos devolve ao tamanho do problema anterior.

### 55:06 · Do gesto de rasgar páginas ao pseudocódigo

O **pseudocódigo** descreve a solução em linguagem organizada antes de escolher a sintaxe de programação. Para executar o exemplo no papel, vamos substituir páginas por uma lista com um contato por posição, numerada a partir de 1. Os nomes estão em ordem alfabética e cada um aparece uma única vez.

```text
início ← 1
fim ← quantidade de contatos

enquanto início ≤ fim
    meio ← parte inteira de ((início + fim) / 2)
    se nome procurado = nome na posição meio
        devolver o telefone dessa posição
    senão se nome procurado vem antes do nome na posição meio
        fim ← meio − 1
    senão
        início ← meio + 1

devolver "Contato não encontrado"
```

A seta significa atribuição. Em `fim ← meio − 1`, calculamos o valor à direita e o guardamos em `fim`. Excluímos o meio porque já examinamos aquela posição. Assim, o intervalo sempre diminui quando a busca continua.

**Execução manual.** Use a mesma lista nas duas buscas.

| Posição | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Nome | Ana | Bia | Caio | David | Eva | Iara | Rui |

| Procurado | Intervalo | Meio | Comparação e decisão |
| --- | --- | --- | --- |
| Eva | 1 a 7 | 4 · David | Eva vem depois. O início passa a 5. |
| Eva | 5 a 7 | 6 · Iara | Eva vem antes. O fim passa a 5. |
| Eva | 5 a 5 | 5 · Eva | Encontramos o contato. |
| Fábio | 1 a 7 | 4 · David | O início passa a 5. |
| Fábio | 5 a 7 | 6 · Iara | O fim passa a 5. |
| Fábio | 5 a 5 | 5 · Eva | Fábio vem depois. O início passa a 6. |
| Fábio | 6 a 5 | — | Não resta posição válida. O contato está ausente. |

A última linha explica uma preocupação central da aula. Um programa também precisa saber o que fazer quando a resposta procurada não existe. Em uma lista vazia, começamos com início igual a 1 e fim igual a 0. O mesmo teste de parada resolve esse caso sem tentar ler um contato.

### 57:12 · Quatro ideias que reaparecem no Scratch

| Conceito | Papel na busca | Exemplo no Scratch |
| --- | --- | --- |
| Função | Executa uma operação, como consultar um nome | Juntar dois textos |
| Expressão booleana | Produz verdadeiro ou falso, como “ainda há posições?” | “O botão do mouse está pressionado?” |
| Condicional | Escolhe uma ação conforme o resultado do teste | Abaixar ou levantar a caneta |
| Laço | Volta a executar um conjunto de passos | Repetir o movimento do gato |

> **Pausa 3** — Se a lista estiver ordenada por sobrenome, por que buscar pelo primeiro nome usando o mesmo descarte de metades pode falhar?

## 4. Por que o gato só diz “David”?

### 59:46 · Do primeiro programa à entrada do usuário

Malan mostra um programa em linguagem C que imprime “Olá, mundo”. O Scratch permite explorar a mesma ideia encaixando blocos. No palco aparece o **ator**, chamado *sprite* em inglês. Na área de programação ficam os roteiros daquele ator. A paleta agrupa os blocos por função.

Para começar, selecione o gato. Em **Eventos**, arraste o bloco da bandeira verde. Em **Aparência**, encaixe abaixo dele o bloco de fala com o texto “Olá, mundo”. Ao clicar na bandeira, o evento inicia a execução e o gato exibe a frase.

Às 1:04:04, a saudação passa a depender de quem está usando o programa. O bloco de pergunta, em **Sensores**, aguarda a digitação. O valor informado fica disponível em `resposta`.

### 1:05:16 · Reproduza o erro antes de corrigi-lo

```text
quando a bandeira verde for clicada
    pergunte "Qual é o seu nome?" e espere
    diga "Olá, "
    diga (resposta)
```

Se digitarmos David, esperamos ler “Olá, David”. Só vemos “David”. Uma hipótese seria que o computador pulou o primeiro comando de fala. Natalie propõe outra explicação. Os dois comandos usam o mesmo balão e a segunda fala substitui a primeira quase imediatamente.

**Teste da hipótese.** Insira uma espera de um segundo entre as falas. Se aparecer “Olá,” e depois “David”, sabemos que ambas foram executadas. A pausa ajuda no diagnóstico, mas ainda produz duas falas separadas.

### 1:07:22 · Construir uma frase antes de exibi-la

Em **Operadores**, encaixe o bloco `junte` dentro de `diga`. Coloque o texto fixo no primeiro espaço e a resposta no segundo.

```text
quando a bandeira verde for clicada
    pergunte "Qual é o seu nome?" e espere
    diga (junte "Olá, " com (resposta))
```

Para ler blocos encaixados, comece pelo mais interno.

| Operação | O que recebe | Resultado |
| --- | --- | --- |
| Perguntar e esperar | A pergunta e a digitação | `resposta` guarda `David` |
| Juntar | `"Olá, "` e `"David"` | O texto `"Olá, David"` |
| Dizer | A frase completa | Um único balão de fala |

Juntar textos chama-se **concatenação**. O espaço depois da vírgula faz parte do primeiro texto. Se você o apagar, o resultado será `Olá,David`. O bloco de junção devolve um valor que outro bloco pode usar. O bloco de fala produz um efeito visível no palco.

### 1:10:03 e 1:29:42 · Reaproveitar a saída de uma função

Na extensão de texto para fala, o professor usa a frase pronta para produzir áudio. Depois testa vozes diferentes. Mais adiante, insere a tradução para o árabe entre a junção e a fala. As extensões demonstradas recorrem a serviços pela internet.

```text
resposta → juntar com a saudação → exibir
resposta → juntar com a saudação → sintetizar voz
resposta → juntar com a saudação → traduzir → exibir
```

Esse encadeamento é uma **composição de funções**. Se a tradução parecer estranha, exiba primeiro o texto antes de traduzi-lo. Isso ajuda a localizar em qual etapa o resultado mudou.

### 1:12:00 · Três miados e uma decisão de projeto

Um clique toca um miado. Copiar o comando três vezes produz três miados seguidos. Malan acrescenta pausas e percebe que qualquer mudança de ritmo agora exige editar vários lugares. O bloco `repita`, em **Controle**, permite registrar o padrão uma única vez.

```text
quando a bandeira verde for clicada
    repita 3 vezes
        toque o som "Miau" até o fim
        espere 1 segundo
```

O programa continua tocando três sons. A vantagem está em poder mudar a quantidade ou a pausa em um lugar só. Observe um detalhe de execução. A espera está dentro do laço, então também acontece depois do terceiro som. Se o próximo comando for exibir “Fim”, essa espera será perceptível.

> **Pausa 4** — Como produzir três miados com apenas duas pausas, sem uma espera depois do último?

## 5. Como um programa continua reagindo enquanto está aberto?

### 1:14:39 · Seguir o ponteiro e desenhar

Quando o gato precisa acompanhar o mouse, o destino pode mudar a qualquer momento. Por isso o professor troca a repetição de quantidade fixa por um laço `para sempre`.

```text
quando a bandeira verde for clicada
    para sempre
        aponte para o ponteiro do mouse
        mova 1 passo
```

A cada volta, o gato recalcula a direção. Malan testa um, dois e vinte passos. Quanto maior o deslocamento por atualização, mais rapidamente o gato se aproxima, mantendo a frequência de atualização. Um passo grande também pode fazê-lo passar do destino quando já está perto.

Para desenhar, Malan troca a aproximação gradual por `vá para o ponteiro do mouse`. A posição do ator passa a acompanhar diretamente o cursor. A extensão **Caneta** acrescenta um estado que persiste entre movimentos. Com a caneta abaixada, mover o ator deixa um traço. Com a caneta levantada, podemos reposicioná-lo.

```text
quando a bandeira verde for clicada
    para sempre
        vá para o ponteiro do mouse
        se o botão do mouse estiver pressionado
            abaixe a caneta
        senão
            levante a caneta
```

Às 1:16:48, Nicholas explica por que o teste precisa ficar dentro do laço. A pessoa pode apertar ou soltar o botão depois que o programa começou. Testá-lo uma única vez congelaria a escolha inicial.

**Experimento.** Desenhe duas letras separadas soltando o mouse entre elas. Se aparecer um pequeno traço depois de soltar, experimente colocar a decisão sobre a caneta antes do movimento. Na ordem da demonstração, o movimento ainda usa o estado deixado pela volta anterior.

### 1:19:10 · Uma variável guarda o que mudou

O **estado** de um programa é o conjunto de informações que influencia seu comportamento naquele instante. Uma variável permite dar nome a um valor que pode mudar. Para contar, precisamos lembrar o número atual entre duas voltas do laço.

```text
quando a bandeira verde for clicada
    defina contador como 1
    para sempre
        diga (contador) por 1 segundo
        adicione 1 a contador
```

| Volta | Valor ao entrar | O que aparece | Valor ao sair |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 2 |
| 2 | 2 | 2 | 3 |
| 3 | 3 | 3 | 4 |

**Definir** substitui o valor. **Adicionar** lê o valor anterior, soma e guarda o resultado. Se movermos a inicialização para dentro do laço, cada volta começa em 1. Se somarmos antes de mostrar, a primeira fala será 2.

### 1:21:03 · Fazer o gato caminhar em vez de deslizar

No projeto de movimento entre bordas, o professor lê um programa já pronto. Vale acompanhar cada mudança pelo efeito que ela produz.

1. **Deslocamento.** O gato anda dez passos por volta.
2. **Colisão.** Ao tocar a borda, inverte o sentido do movimento horizontal. O estilo de rotação esquerda-direita evita que fique de cabeça para baixo.
3. **Animação.** A troca entre duas fantasias com posições diferentes das patas cria a impressão de caminhada. É o princípio do livrinho de animação da primeira metade da aula.
4. **Som.** Malan grava uma exclamação, corta o início da gravação e associa o som ao contato com a borda.

Um teste simples separa posição e aparência. Remova o movimento e mantenha a troca de fantasias. O gato parece caminhar parado. Faça o inverso e ele desliza sem mexer as patas.

### 1:24:41 · Um programa pode estar ativo sem produzir saída

No exemplo do carinho, o gato verifica continuamente se está tocando o ponteiro. Enquanto a resposta for falsa, não há som. Se o ponteiro permanecer sobre ele, ao terminar um miado o laço pode iniciar outro. O programa continua verificando a condição mesmo quando o palco parece parado.

No exemplo seguinte, **dois roteiros do leão-marinho** começam com a mesma bandeira verde. Eles progridem de forma concorrente e compartilham a variável `mudo`.

| Roteiro | O que observa | O que faz |
| --- | --- | --- |
| Som | Valor de `mudo` | Inicia um novo som quando o valor é falso |
| Teclado | Barra de espaço | Alterna `mudo` entre verdadeiro e falso |

Com `mudo` inicialmente falso, o som está habilitado. Ao mudar para verdadeiro, o roteiro de som continua executando, mas deixa de iniciar novos sons. O roteiro do teclado permanece disponível para reativá-los.

**Teste complementar.** Se o programa verificar a tecla muitas vezes por segundo, manter a barra pressionada pode provocar várias trocas. Para obter uma troca por pressionamento, espere a tecla ser solta antes de aceitar o próximo toque.

### 1:26:47 · Eventos e mensagens entre atores

A bandeira verde é apenas um dos eventos que podem iniciar um roteiro. Com a extensão de detecção de vídeo, Malan usa o movimento captado pela câmera. Ele aumenta o limiar de 10 para 50 e associa um miado ao evento de movimento acima desse valor.

Às 1:28:42, dois atores demonstram outra forma de evento. O ator laranja responde ao teclado. O azul aguarda uma **mensagem transmitida** pelo laranja. Abaixo, damos à mensagem o nome `chamado`.

```text
Ator laranja
    quando a bandeira verde for clicada
        para sempre
            se a tecla espaço estiver pressionada
                diga "Marco" por 2 segundos
                transmita "chamado"

Ator azul
    quando receber "chamado"
        diga "Polo" por 2 segundos
```

A fala aparece para a pessoa que está assistindo. A mensagem é um sinal interno que inicia outro roteiro. Para verificar a diferença, troque apenas “Marco” por “Olá”. O azul ainda dirá “Polo”. Agora mude o nome da mensagem somente no emissor. O azul deixará de responder.

> **Pausa 5** — No leão-marinho, o roteiro de som precisa saber se o som está habilitado agora. Em Marco e Polo, o azul precisa saber que chegou sua vez. Qual mecanismo atende a cada necessidade?

## 6. Como transformar um conjunto de blocos em uma operação?

### 1:30:57 · Do laço à abstração

Malan retorna aos miados. Primeiro eliminou as cópias com um laço. Agora quer que seja possível ler o programa principal e entender a intenção sem examinar os comandos de som e espera.

Em **Meus Blocos**, ele cria um bloco personalizado para miar. Na primeira versão, o programa principal ainda controla a repetição. Depois, ele acrescenta uma entrada chamada `n` e move a repetição para a definição.

```text
defina miar (n) vezes
    repita (n) vezes
        toque o som "Miau" até o fim
        espere 1 segundo

quando a bandeira verde for clicada
    miar (3) vezes
```

- A **definição** descreve como realizar a operação.
- O **parâmetro** `n` representa a quantidade que será recebida.
- O **argumento** `3` é o valor fornecido nessa chamada.
- A **chamada** pede que o programa execute a operação.

Essa separação é a **abstração**. Quem usa o bloco precisa saber o que ele faz e qual entrada fornecer. Quem mantém o bloco pode mudar o som ou a pausa em um único lugar. O mesmo raciocínio já estava presente quando usamos `junte` sem precisar construir um mecanismo de manipulação de texto.

**Confira no papel.** Chamar `miar (0) vezes` não executa o corpo do laço. Chamar `miar (2) vezes` e depois `miar (3) vezes` produz cinco miados. Em cada chamada, o parâmetro recebe o valor correspondente.

### 1:35:21 · Como os projetos finais combinam os conceitos

Na história interativa do pão de gengibre, aceitar uma maçã, recusá-la e aceitar um bolinho ou recusar ambos produz caminhos diferentes. Para testar a história, é preciso reiniciá-la e experimentar as escolhas. Ver apenas um desfecho deixa outros caminhos sem verificação.

No jogo de coleta de lixo, Malan descreve a ordem em que construiu o projeto. Primeiro colocou elementos visuais no palco. Depois fez um objeto cair. Só então conectou o movimento ao mouse. A tabela reconstrói uma sequência de testes para esse tipo de projeto.

| Etapa | Comportamento acrescentado | Como verificar |
| --- | --- | --- |
| 1 | Exibir objeto e lixeira | Ambos aparecem nas posições esperadas? |
| 2 | Fazer um objeto cair | Ele se desloca para baixo sem intervenção? |
| 3 | Permitir que seja arrastado | O objeto acompanha o ponteiro só durante o arraste? |
| 4 | Detectar entrega | Soltar fora da lixeira deixa a pontuação igual? |
| 5 | Registrar o ponto | Uma entrega vale exatamente um ponto? |
| 6 | Repetir com novos objetos | A pontuação anterior é preservada? |

O teste da etapa 5 revela um problema frequente. Se um objeto permanecer tocando a lixeira por dez voltas do laço, somar um ponto em cada volta renderá dez pontos. Uma solução é retirar o objeto entregue da área de contato antes da próxima verificação. Outra é guardar se aquela entrega já foi contabilizada.

Na conclusão, Malan apresenta o projeto de Andrew Berry e relaciona o raciocínio algorítmico à análise de dados e às simulações no esporte. A transcrição termina quando ele anuncia a exibição do projeto, em 1:39:31.

> **Pausa 6** — Se você quiser mudar todos os intervalos entre miados para meio segundo, onde fará a alteração? E se quiser mudar apenas uma chamada de três para cinco miados?

## Prática guiada · Construa um contador de entregas

Esta atividade complementar combina os exemplos da aula. O objetivo é contar uma entrega por contato, mesmo se o objeto ficar sobre a lixeira.

1. Crie dois atores, um objeto e uma lixeira. Faça apenas o objeto acompanhar o ponteiro.
2. Crie a variável `pontos` e defina seu valor como zero ao clicar na bandeira.
3. Dentro do laço de movimento, teste o contato com a lixeira. Some um ponto quando houver contato.
4. Mantenha o objeto sobre a lixeira e observe o contador. Explique o resultado antes de alterar os blocos.
5. Crie uma variável `em contato`. Use 0 para indicar que o objeto estava fora e 1 para indicar que estava dentro. Atualize essa memória a cada volta.

**Critério de conclusão.** Entrar na lixeira, permanecer sobre ela, sair e entrar outra vez deve produzir os valores 1, 1, 1 e 2. Reiniciar com o objeto fora deve mostrar zero.

<details>
<summary>Conferir uma solução e entender por que funciona</summary>

```text
quando a bandeira verde for clicada
    defina pontos como 0
    defina em contato como 0
    para sempre
        vá para o ponteiro do mouse
        se estiver tocando na lixeira
            se (em contato) = 0
                adicione 1 a pontos
            defina em contato como 1
        senão
            defina em contato como 0
```

O sensor informa a situação atual. A variável guarda a situação anterior. Só há uma nova entrada quando o sensor indica contato e a memória ainda vale zero. O objeto pode permanecer dentro por muitas voltas sem produzir outro ponto. Como o movimento continua no laço, ele também consegue sair da lixeira.

</details>

## Respostas às pausas

<details>
<summary>Abra depois de tentar responder no caderno</summary>

1. **Quatro lâmpadas.** Há 16 padrões. O maior valor é 15. Para formar 13, use 8 + 4 + 1, ou seja, `1101`.
2. **Três números.** Precisamos conhecer a convenção de interpretação. Como caracteres ASCII, obtemos `HI!`. Como intensidades RGB, obtemos um pixel.
3. **Ordem de busca.** Uma lista por sobrenome pode colocar David Alves antes de Ana Silva. Comparar apenas os primeiros nomes pode eliminar a metade que contém David.
4. **Duas pausas.** Repita duas vezes o par “tocar até o fim e esperar”. Depois do laço, toque o terceiro miado sem esperar mais um segundo.
5. **Estado e evento.** A variável compartilhada registra se o som está habilitado. A transmissão da mensagem avisa ao ator azul quando responder.
6. **Definição e chamada.** Altere a espera dentro da definição para mudar o intervalo em todos os usos. Troque o argumento de 3 para 5 apenas na chamada desejada.

</details>

**Ao encerrar o estudo**, registre no caderno a última pausa que conseguiu explicar e o primeiro passo que quer testar na próxima sessão.
