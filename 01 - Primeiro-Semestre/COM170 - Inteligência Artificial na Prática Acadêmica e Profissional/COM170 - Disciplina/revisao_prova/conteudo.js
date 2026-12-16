/**
 * COM170 — Revisão para a prova presencial
 * Fonte única: e-book oficial de revisão (quinzena-08/Q8_M1-E-book.pdf)
 * + cadernos do próprio estudante (conteudo_q3_m2.md e conteudo_q3_m3.md, para as duas tríades).
 *
 * Formato dos cartões:  f = frente (pergunta)  |  b = verso (resposta)
 *                       p = "na prova" (como o conceito aparece em um caso)
 *                       x = armadilha (o que a banca costuma trocar)
 */

const VISAO_GERAL = {
  movimentos: [
    { nome: "1º movimento: Desnaturalização", quinzenas: "Q1 e Q2", pergunta: "O que está acontecendo aqui que eu não estava vendo?", ideia: "Tornar visível o que o hábito e a interface escondem." },
    { nome: "2º movimento: Reconstrução consciente", quinzenas: "Q3 a Q7", pergunta: "Como eu quero agir a partir do que aprendi?", ideia: "Usar a ferramenta com intenção e assumir a responsabilidade pelo que produzo com ela." }
  ],
  etapas: [
    { nome: "VER", sub: "o que o uso esconde", q: "Q1 • O que é (e o que não é) IA\nQ2 • Por dentro dos modelos de linguagem" },
    { nome: "DECIDIR", sub: "quando e como usar", q: "Q3 • Competências em transformação\nQ4 • Engenharia de contexto" },
    { nome: "JULGAR", sub: "se está certo e se é justo", q: "Q5 • IA na prática acadêmica (está certo?)\nQ6 • Ética como estrutura (é justo?)" },
    { nome: "RESPONDER", sub: "pelo que entrega", q: "Q7 • Autoria assistida (o texto é seu?)" }
  ],
  regraDeOuro: "Na prova, os conceitos aparecem em situações NOVAS. Reconhecer o conceito dentro de um caso vale mais do que repetir a definição. (frase do próprio e-book de revisão)",
  taticas: [
    "Leia o final do enunciado primeiro (o que ele pede: \"identifique…\"). Depois leia o caso.",
    "Sublinhe mentalmente 1 palavra-chave do caso. Pergunte: \"qual conceito é este?\"",
    "Antes de olhar as alternativas, diga com as suas palavras qual seria a resposta.",
    "Elimine por conceito, nunca por tamanho. Alternativa comprida não é a certa só por ser comprida.",
    "Desconfie de palavras absolutas (\"sempre\", \"nunca\", \"garante\", \"prova que\") e de \"porque\" que troca causa por consequência.",
    "Alternativa bonita que mistura dois conceitos parecidos é a armadilha clássica. Confirme os dois.",
    "Travou? Marque, passe para a próxima, volte depois. Não gaste 10 min em uma só.",
    "Respire quando bater o branco. Releia o caso, não a alternativa."
  ]
};

const QUINZENAS = [
  /* ============================ Q1 ============================ */
  {
    n: 1, titulo: "O que é (e o que não é) IA", etapa: "VER",
    pergunta: "O que caracteriza um sistema de IA, e quais já fazem parte da sua rotina?",
    eixos: [
      { n: "1 DEFINIR", c: "Definição que muda com o tempo • Quatro paradigmas • Agente racional • Turing e Quarto Chinês", q: "Qual objetivo o sistema persegue, e quem o escolheu?" },
      { n: "2 APRENDER", c: "Três tipos de aprendizado • Três gerações de IA • Caixa-preta", q: "Que informação o sistema recebe no treino? A decisão pode ser explicada?" },
      { n: "3 CUSTO FORA DA TELA", c: "Mito da imaterialidade • Treinamento e inferência • Ghost work • Externalidade", q: "Quem arca com o custo, e quantas vezes ele se repete?" },
      { n: "4 NATURALIZAÇÃO", c: "Quatro ilusões • Viés algorítmico • Desnaturalização", q: "O que deixou de ser questionado? Para quem o sistema erra mais?" }
    ],
    cartas: [
      { f: "O que é um AGENTE RACIONAL?", b: "Sistema que <b>percebe</b> o ambiente, <b>processa</b> as informações e <b>age</b> para cumprir um <b>objetivo definido</b>. É o paradigma que predomina na IA atual.", p: "App de rotas, sistema de recomendação.", x: "Todo sistema de IA persegue um objetivo definido por PESSOAS. Não existe IA 'sem objetivo'." },
      { f: "Os 4 paradigmas de Russell e Norvig nascem de quais DUAS escolhas?", b: "(1) o sistema <b>pensa</b> ou <b>age</b>? (2) a referência é o <b>desempenho humano</b> ou a <b>racionalidade</b>?<br>• Pensar como humano: primeiras redes neurais<br>• Pensar racionalmente: lógica, sistemas especialistas (se…então)<br>• Agir como humano: Teste de Turing<br>• Agir racionalmente: agente racional", p: "Sistema especialista com regras 'se… então…' = pensar racionalmente.", x: "Não confunda 'agir racionalmente' (melhor ação p/ objetivo) com 'pensar racionalmente' (lógica formal)." },
      { f: "Teste de Turing × Quarto Chinês: o que cada um diz?", b: "<b>Turing (1950):</b> se a conversa não se distingue da de uma pessoa, a máquina pode ser considerada inteligente. Avalia <b>só o comportamento</b>.<br><b>Searle (1980), Quarto Chinês:</b> seguir um manual de regras e devolver respostas certas <b>não prova compreensão</b>. Manipular símbolos ≠ entender.", p: "Chatbot convincente que não 'entende' nada = argumento de Searle.", x: "Turing olha comportamento; Searle questiona se há compreensão por trás." },
      { f: "Por que 'a definição de IA muda com o tempo'?", b: "Quando um problema passa a ser resolvido por computador, a solução <b>deixa de parecer inteligente</b>. Ex.: depois que o Deep Blue venceu Kasparov (1997), jogar xadrez passou a ser visto como cálculo." },
      { f: "Como identificar o TIPO de aprendizado de máquina?", b: "Pergunta 1: cada exemplo do treino veio com a <b>resposta certa</b>?<br>• SIM → <b>Supervisionado</b> (rótulos; como estudar com gabarito). Ex.: filtro de spam.<br>• NÃO → pergunta 2: o sistema age e recebe <b>recompensa/penalidade</b>?<br>&nbsp;&nbsp;• SIM → <b>Por reforço</b> (tentativa e erro). Ex.: aprende jogo jogando contra si mesmo.<br>&nbsp;&nbsp;• NÃO → <b>Não supervisionado</b> (sem gabarito, acha grupos). Ex.: agrupar clientes parecidos.", p: "Leia o que o sistema RECEBEU no treino. É isso que decide.", x: "Reforço NÃO tem rótulo; tem recompensa. Não supervisionado não tem nem um nem outro." },
      { f: "As 3 gerações de IA: onde fica o conhecimento em cada uma?", b: "<b>Simbólica:</b> em regras 'se… então…' escritas por especialistas. Vantagem: rastreável. Limite: falha no que as regras não previram.<br><b>Conexionista:</b> nos <b>pesos</b> de uma rede neural ajustados com exemplos. Aprende padrões que ninguém escreveu; difícil de explicar.<br><b>Generativa:</b> em redes neurais de grande porte que produzem conteúdo novo e plausível. O plausível pode ser falso.", x: "Caixa-preta = conhece-se entrada e saída, mas não o caminho entre elas." },
      { f: "Mito da imaterialidade, treinamento, inferência, ghost work, externalidade. Defina.", b: "<b>Mito da imaterialidade:</b> crença de que computação não tem consequência física (Crawford, 2021: mineração, fábricas, centros de dados com energia e água).<br><b>Treinamento:</b> acontece uma vez (ou poucas), alto consumo.<br><b>Inferência:</b> cada uso do modelo; pequeno, mas repetido milhões de vezes por dia.<br><b>Ghost work:</b> trabalho humano pouco visível (rotular dados, moderar conteúdo). Ex.: trabalhadores no Quênia por menos de 2 dólares/hora (Time, 2023).<br><b>Externalidade:</b> custo real fora do preço pago, que recai sobre outros ou sobre o ambiente.", x: "Treino = pico único, inferência = soma de milhões de pequenos usos." },
      { f: "O que é NATURALIZAÇÃO e quais as 4 ILUSÕES que ela produz?", b: "Naturalização: a tecnologia passa a parecer natural, inevitável e óbvia, e <b>deixa de ser questionada</b>. (Ex.: 'não uso IA' e abre o Waze todo dia.)<br><b>Confiabilidade</b> (IA sabe a resposta → gera o texto mais plausível, que pode ser falso) • <b>Neutralidade</b> (máquina é imparcial → herda desigualdades dos dados) • <b>Gratuidade</b> (não tem custo → energia, água, trabalho humano) • <b>Universalidade</b> (funciona igual p/ todos → melhor em inglês e nos grupos mais representados)." },
      { f: "O que é VIÉS ALGORÍTMICO? Dê os dois exemplos do e-book.", b: "Resultados sistematicamente mais precisos ou favoráveis a alguns grupos, em geral <b>herdados dos dados de treino</b>.<br>• Classificação de gênero em fotos errava muito mais com mulheres de pele mais escura (Buolamwini e Gebru, 2018).<br>• Triagem de currículos da Amazon rebaixava candidaturas com a palavra 'women's' (Dastin, 2018).", x: "O viés não precisa de intenção de ninguém: vem dos dados." }
    ],
    caso: {
      e: "Um aplicativo de música monta todos os dias uma lista personalizada, a partir das faixas que você ouviu, pulou ou repetiu. A lista chega pronta, sem custo aparente, e muitas pessoas passam a ouvir só o que ela sugere. Que conceito de cada eixo ajuda a descrever isso?",
      r: "<b>Definir:</b> agente racional, com objetivo escolhido pela empresa (ex.: aumentar o tempo de escuta).<br><b>Aprender:</b> ajusta as recomendações com o histórico de cada pessoa.<br><b>Custo fora da tela:</b> cada lista é uma inferência rodando em centro de dados.<br><b>Naturalização:</b> ouvir só o que a lista sugere, sem perguntar com que critério foi montada."
    }
  },

  /* ============================ Q2 ============================ */
  {
    n: 2, titulo: "Por dentro dos modelos de linguagem", etapa: "VER",
    pergunta: "O que acontece entre a sua pergunta e a resposta, e por que uma resposta convincente pode estar errada?",
    eixos: [
      { n: "1 REPRESENTAR", c: "Token e tokenização • Embedding • Mapa de significados • Português usa mais tokens", q: "Como o texto virou número, e o que fica perto de quê no mapa?" },
      { n: "2 GERAR", c: "Mecanismo de atenção • Probabilidade do próximo token • Temperatura • Resposta estimada, sem consulta", q: "O modelo consultou uma fonte ou calculou uma probabilidade?" },
      { n: "3 ERRAR", c: "Alucinação estrutural • Memória paramétrica • Intrínseca e extrínseca • Cinco tipos de erro", q: "Que tipo de erro apareceu, e em que parte da resposta ele está?" },
      { n: "4 AJUSTAR", c: "RLHF • Ghost work • Ilusão de universalidade • Voz padronizada", q: "De quem é a preferência, e para quem o modelo funciona melhor?" }
    ],
    cartas: [
      { f: "Token, tokenização, embedding. Defina os três.", b: "<b>Token:</b> pedaço de texto (palavra curta, sílaba, sufixo, pontuação) associado a um número num dicionário fixo, montado antes do treino.<br><b>Tokenização:</b> o corte do texto em tokens.<br><b>Embedding:</b> lista de números que dá a cada token uma posição num <b>mapa de significados</b>. Tokens usados em contextos parecidos ficam <b>próximos</b>.", x: "Ninguém escreveu as posições: o modelo as aprendeu observando bilhões de frases (padrão estatístico de uso)." },
      { f: "Por que o português gasta MAIS tokens que o inglês?", b: "O dicionário de tokens foi montado <b>principalmente com textos em inglês</b>. Palavras do português são cortadas em mais pedaços (a frase do e-book: 6 tokens em inglês, 10 em português).<br>Efeito: <b>maior custo</b> de processamento e <b>ocupa mais</b> a janela de contexto.", p: "Caso que compara idiomas = ilusão de universalidade.", x: "Janela de contexto = limite de tokens que o modelo considera de uma vez." },
      { f: "O que faz o MECANISMO DE ATENÇÃO?", b: "Mede quanto cada token se relaciona com os demais e distribui pesos entre eles (Vaswani et al., 2017, equipe do Google). É o que dá <b>coerência</b> ao texto, por exemplo distinguir 'banco da praça' de 'banco digital'." },
      { f: "Quais as 5 etapas da geração de uma resposta? Em qual o modelo confere se é verdade?", b: "1 Tokens → 2 Embeddings → 3 Atenção → 4 Chances (probabilidade de cada token vir a seguir) → 5 Escolha (a temperatura regula o sorteio; o token entra no texto; <b>o ciclo repete</b> a cada token).<br><b>Em NENHUMA etapa o modelo confere se a frase é verdadeira.</b>", p: "Texto coerente do começo ao fim e ainda assim falso = é assim que o modelo funciona." },
      { f: "O que a TEMPERATURA faz?", b: "Ajusta a distribuição de probabilidade (lista de chances que soma 100%).<br>• <b>Baixa:</b> a chance se <b>concentra</b> nas opções mais prováveis → respostas variam pouco.<br>• <b>Alta:</b> a chance se <b>espalha</b> → respostas variam mais.<br>Nas plataformas de uso geral, o valor é definido pela empresa e não aparece para quem usa." },
      { f: "Modelo de linguagem × buscador (Google): qual a diferença?", b: "<b>Buscador:</b> recupera documentos que já existem e mostra o endereço, para você conferir.<br><b>Modelo:</b> <b>estima a continuação</b> do texto a partir de padrões do treino, <b>sem consultar fonte alguma</b>.", p: "'A IA pesquisou e confirmou' é uma falsa premissa em modelo sem busca." },
      { f: "ALUCINAÇÃO: o que é, é estrutural? O modelo 'mente'? Intrínseca × extrínseca?", b: "Informação falsa/inventada apresentada como afirmação confiável. É <b>estrutural</b>: o treino busca a sequência mais plausível e nenhuma etapa confere a verdade. <b>O modelo não mente</b>, porque mentir exige intenção.<br><b>Intrínseca:</b> o texto <b>contradiz</b> o material fornecido.<br><b>Extrínseca:</b> <b>acrescenta</b> informação que não está no material e não pode ser conferida nele.<br><b>Memória paramétrica:</b> conhecimento nos pesos, congelado na data do fim do treino.", p: "Resumo de artigo com número que não está no artigo = extrínseca. Caso Mata v. Avianca: 6 decisões inexistentes, multa de 5 mil dólares.", x: "Contradiz o material = intrínseca. Acrescenta algo fora dele = extrínseca." },
      { f: "Os 5 TIPOS DE ERRO e o análogo humano de cada um", b: "<b>Alucinação factual</b> = o BLEFE (dado falso com segurança: referência que não existe)<br><b>Viés de corpus</b> = o PRECONCEITO AUTOMÁTICO (repete padrões do treino: enfermeira mulher, engenheiro homem)<br><b>Vagueza confortável</b> = a EVASÃO (parece dizer muito e não responde: 'depende de vários fatores')<br><b>Coerência sem verdade</b> = o SOFISMA (bem estruturado, convincente, conteúdo falso)<br><b>Ausência de contexto</b> = a GENERALIZAÇÃO (responde à versão genérica: plantio do milho pelo hemisfério norte)", p: "Identifique ONDE está o erro: no dado (factual) ou no raciocínio (sofisma); no treino (viés) ou na falta de contexto da pergunta." },
      { f: "RLHF (Reinforcement Learning from Human Feedback, aprendizado por reforço a partir de avaliações humanas): as 4 etapas e o que ele NÃO garante", b: "<b>1 Geração</b> (várias respostas ao mesmo pedido) → <b>2 Comparação</b> (avaliadores humanos ordenam, com critérios da empresa) → <b>3 Modelo de recompensa</b> (segundo modelo aprende a imitar esse julgamento) → <b>4 Ajuste</b> (aprendizado por reforço para obter notas altas).<br>O modelo aprende o que os avaliadores <b>preferiram</b>, e preferência <b>nem sempre é verdade</b>.<br>Ligações: avaliadores = <b>ghost work</b>; ~93% do material do GPT-3 em inglês = <b>ilusão de universalidade</b>; média dos textos + RLHF = <b>voz padronizada</b>.", x: "Pré-treino só prevê o próximo token; o tom cordial vem do ajuste (RLHF)." }
    ],
    caso: {
      e: "Uma estudante envia a um assistente um artigo sobre manutenção preventiva e pede resumo e 3 referências. O resumo diz que o método reduziu paradas em 35%, número que não está no artigo. Das 3 referências, 2 existem; a terceira tem autores conhecidos, título plausível e revista real, mas não existe. Que conceitos explicam, e o que ela faz antes de usar?",
      r: "<b>Errar:</b> o 35% acrescentado = alucinação <b>extrínseca</b>. A referência inexistente = alucinação <b>factual</b> (o blefe), como no caso Mata v. Avianca.<br><b>Gerar:</b> o modelo produziu a sequência mais provável; nenhuma etapa conferiu se o número ou a obra existiam.<br><b>O que fazer:</b> comparar cada dado do resumo com o artigo e localizar cada referência na fonte original antes de citar."
    }
  },

  /* ============================ Q3 ============================ */
  {
    n: 3, titulo: "Competências em transformação", etapa: "DECIDIR",
    pergunta: "O que muda nas competências do seu campo com a IA, e com que critério você decide como usá-la?",
    eixos: [
      { n: "1 CLASSIFICAR", c: "Leituras sobre IA e trabalho • Exposição de tarefas • Taxonomia Bailey • Quem responde pelo resultado", q: "O que a ferramenta faz, e o que continua com você?" },
      { n: "2 DIVIDIR O TRABALHO", c: "Modo Centauro • Modo Ciborgue • Auditabilidade • Três perguntas de divisão", q: "Quando a divisão do trabalho foi decidida?" },
      { n: "3 VERIFICAR", c: "Fronteira irregular • Frequência nos dados • Tom confiante • Três perguntas de verificação", q: "Se houver um erro, você vai perceber?" },
      { n: "4 CUSTO DO USO", c: "Tipo de tarefa • Quantidade de usos • Idas e voltas por sessão", q: "Que tarefa, e quantas vezes ela se repete?" }
    ],
    cartas: [
      { f: "As 3 leituras sobre IA e trabalho", b: "<b>Determinista:</b> o avanço da tecnologia é destino já traçado.<br><b>Negacionista:</b> nega que haja mudança de fundo.<br><b>Crítica:</b> aceita que há mudança e pergunta <b>ONDE</b>, exatamente, ela incide.", x: "Determinista e negacionista se parecem: as duas fecham a pergunta (uma diz 'vai tudo mudar, nada a fazer', a outra 'nada muda')." },
      { f: "O que é 'exposição à IA generativa', medida da Organização Internacional do Trabalho (OIT)?", b: "Tamanho da <b>sobreposição</b> entre as tarefas de uma ocupação e o que a IA generativa consegue executar. 1 em cada 4 trabalhadores do mundo está em ocupação com alguma exposição; 3,3% do emprego mundial está na faixa mais alta (OIT, 2025).", x: "É medida de sobreposição de TAREFAS, não uma previsão de que o emprego acabará." },
      { f: "TAXONOMIA BAILEY: as 4 categorias e a pergunta de cada uma", b: "<b>Duradoura (Enduring):</b> o que continua sendo MEU, mesmo com a máquina no trabalho? (responder por decisão técnica, raciocínio ético, defender um relatório)<br><b>Em evolução (Evolving):</b> o que ainda faço, mas de jeito DIFERENTE? (depurar código avaliando sugestões)<br><b>Emergente (Emerging):</b> o que passei a PRECISAR saber porque a IA existe? (letramento em IA, auditar resultado, engenharia de contexto, detecção de viés)<br><b>Em declínio (Diminishing):</b> o que ainda entendo, mas passei a DELEGAR em vez de executar à mão? (tabulação manual, relatório padronizado)", p: "Compare o que a IA já faz com o que continua com você. Classifique e justifique por que NÃO é a categoria vizinha.", x: "Erros comuns: tudo 'em declínio' (ansiedade) ou tudo 'duradoura' (negação). Emergente só vale se só existe por causa da IA." },
      { f: "Quem responde pelo resultado produzido com IA? Qual caso ilustra?", b: "<b>Quem entrega responde por ele.</b> A ferramenta executa; a responsabilidade não se delega.<br>Moffatt v. Air Canada (2024): a companhia disse que o atendente virtual era 'entidade separada'; o tribunal decidiu que a empresa <b>responde pelo que publica</b>." },
      { f: "CENTAURO × CIBORGUE", b: "<b>Centauro:</b> a divisão do trabalho é decidida <b>ANTES de começar</b>; você define o que é seu e o que delega, e sabe apontar onde cada parte termina. Já nasce <b>auditável</b>.<br><b>Ciborgue:</b> você e a ferramenta se alternam em trocas contínuas; a divisão acontece <b>DURANTE</b>. Bom na fase exploratória; risco: o rascunho virar entrega sem ninguém decidir isso. A auditabilidade depende de <b>registrar a origem</b> de cada parte.<br>(Experimento Harvard Business School, 758 consultores: Dell'Acqua et al., 2023; Mollick, 2024.)", x: "A diferença NÃO é qualidade, número de consultas nem tempo gasto. É QUANDO a divisão foi decidida." },
      { f: "As TRÊS PERGUNTAS de cada momento (antes × depois)", b: "<b>ANTES de começar</b> (decide o modo Centauro/Ciborgue):<br>• <b>Auditabilidade:</b> se perguntarem de onde veio cada parte, eu respondo?<br>• <b>Ganho de aprendizado:</b> fazer sozinho ensina algo que preciso dominar?<br>• <b>Criticidade:</b> um erro aqui tem consequência séria?<br><b>DEPOIS que o resultado chega</b> (decide se confere):<br>• <b>Verificabilidade:</b> eu teria base para perceber um erro?<br>• <b>Ganho de aprendizado:</b> (vale nos dois momentos)<br>• <b>Raridade:</b> envolve dado local, recente ou interno?", p: "Pergunta no caso é 'antes de abrir a ferramenta'? Divisão. É 'o resultado já chegou'? Conferência.", x: "Auditabilidade (antes, externa: provar a origem) ≠ Verificabilidade (depois, interna: eu enxergaria o erro?)." },
      { f: "FRONTEIRA IRREGULAR, frequência nos dados e tom confiante", b: "<b>Fronteira irregular:</b> o limite de competência da IA <b>não acompanha a dificuldade aparente</b> da tarefa. Dentro dela, qualidade >40% superior; fora, quem usou a ferramenta teve <b>19 pontos percentuais a menos</b> de chance de acertar.<br><b>Frequência nos dados (Kandpal et al., 2023):</b> o acerto acompanha a quantidade de documentos sobre o assunto no pré-treino. Regras de instituição, normas recentes e terminologia interna são <b>raras</b>.<br><b>Tom confiante:</b> o modelo é treinado como numa prova em que chutar pontua e 'não sei' vale zero; por isso <b>o tom não indica se está certo</b>.", p: "Juros compostos (muito documentado) × regulamento deste semestre (raro): o segundo exige conferência, mesmo com o mesmo tom seguro." },
      { f: "Como calcular o CUSTO de um plano de uso da IA?", b: "<b>Consumo total = custo de cada uso × número de vezes que se repete.</b><br>Energia a cada mil usos (modelos abertos, laboratório): classificar texto 0,002 kWh (~1/10 de carga de celular) • gerar texto 0,047 (~2 cargas) • gerar imagem 2,907 (~130 cargas).<br>Cada ida e volta é um novo pedido; sessões com muitas trocas (comum no Ciborgue) gastam mais que sessões planejadas.", x: "Valor medido em laboratório com modelos abertos não vale automaticamente para um serviço comercial. A hierarquia (imagem ≫ texto) se sustenta; a razão exata depende do escopo." }
    ],
    caso: {
      e: "Joana, técnica de segurança do trabalho, usa IA para transcrever e resumir reuniões; revisa o resumo (ela participou) e assina. Aprendeu a escrever instruções p/ a ferramenta montar o resumo no formato da empresa. A decisão de interditar uma área é dela. Num resumo, a ferramenta atribuiu a um mestre de obras uma fala que ele não fez. Que conceitos descrevem a situação?",
      r: "<b>Classificar:</b> escrever as instruções = competência <b>emergente</b> (existe porque a IA existe). Decidir a interdição = <b>duradoura</b> (julgamento e responsabilidade ficam com Joana, que também responde pelo resumo que assina).<br><b>Verificar:</b> como participou da reunião, Joana tem <b>verificabilidade</b>; a revisão antes de assinar faz parte do trabalho."
    }
  },

  /* ============================ Q4 ============================ */
  {
    n: 4, titulo: "Engenharia de contexto", etapa: "DECIDIR",
    pergunta: "O que precisa estar escrito na conversa para que a resposta sirva?",
    eixos: [
      { n: "1 JANELA DE CONTEXTO", c: "O que o modelo lê • Prompt, instrução e contexto • Engenharia de prompt e de contexto", q: "O que estava escrito na janela quando você fez o pedido?" },
      { n: "2 QUATRO COMPONENTES", c: "Papel, Objetivo, Restrições, Formato • Decomposição • Instrução verificável", q: "Para que serve o texto, e como você vai conferir?" },
      { n: "3 TRÊS LIMITES", c: "Limite de janela • Limite de domínio • Limite de verificação", q: "O erro vem da janela, do treinamento ou de quem confere?" },
      { n: "4 CICLO DE ITERAÇÃO", c: "Critérios escritos antes • Um componente por vez • Ficha de quatro linhas", q: "O que você mudou, e o que essa mudança explica?" }
    ],
    cartas: [
      { f: "O que é a JANELA DE CONTEXTO e o que fica FORA dela?", b: "É o <b>texto único que o modelo lê antes de responder</b>: ordens fixas da ferramenta (que você não vê) + histórico da conversa + fontes fornecidas (anexos, trechos colados) + exemplos + a instrução.<br><b>Fora:</b> o que você sabe e não escreveu; conversas anteriores. O treino terminou antes de você chegar e não incluiu nada seu. <b>Conversa nova começa sem o histórico da anterior.</b><br>Busca na internet e 'memória' só chegam ao modelo quando o programa da ferramenta as coloca na janela.", p: "A resposta ignorou um dado que 'estava na planilha da usuária' → o dado nunca entrou na janela." },
      { f: "Prompt × instrução × contexto. Engenharia de prompt × de contexto", b: "<b>Prompt:</b> a linha que você envia. <b>Instrução:</b> tudo que você digitou na mensagem. <b>Contexto:</b> tudo que está na janela, <b>inclusive o que você não digitou</b>.<br><b>Eng. de prompt:</b> construir bem a instrução. <b>Eng. de contexto:</b> decidir o que entra na janela e o que fica de fora. <b>A primeira está dentro da segunda.</b>" },
      { f: "Os 4 COMPONENTES da instrução e a pergunta de cada um", b: "<b>Papel:</b> quem escreve, e para quem?<br><b>Objetivo:</b> para que serve o texto? Que efeito precisa ter?<br><b>Restrições:</b> o que o texto NÃO pode fazer?<br><b>Formato:</b> como o texto se apresenta?<br><b>Objetivo e Restrições pesam mais</b>: geram critério para conferir o resultado. Papel e Formato ajustam o que já está de pé.", p: "'Faça um comunicado' só diz a forma. Faltam Objetivo, Papel e Restrições que se conferem.", x: "Papel define vocabulário, formalidade e tipo de texto. Colocar um papel NÃO aumentou o acerto factual (Zheng et al., 2024)." },
      { f: "O que é INSTRUÇÃO VERIFICÁVEL? Dê um exemplo.", b: "Exigência que qualquer pessoa confere olhando o resultado, sem discussão.<br>'No máximo cinco linhas' (verificável) em vez de 'seja breve'. Lista de palavras proibidas em vez de 'sem alarmismo'." },
      { f: "Os 3 LIMITES e a providência de cada um", b: "<b>Janela:</b> a informação não foi enviada ou se perdeu no excesso/no meio da pilha. → <b>Fornecer o que falta</b>, cortar o que sobra, pôr o decisivo no começo ou no fim.<br><b>Domínio:</b> o assunto aparece pouco nos textos do treino e o modelo responde com a mesma segurança. → Tratar referência, número, norma e data como <b>hipótese</b>; conferir na <b>fonte primária</b>.<br><b>Verificação:</b> você não tem conhecimento para perceber o erro. → Critérios verificáveis; buscar outra fonte ou alguém que entenda.<br>Retomam: janela/tokens (Q2); alucinação, frequência e fronteira irregular (Q3); verificabilidade (Q3).", p: "TESTE: 'se eu fornecesse agora, na conversa, a informação que falta, resolveria?' SIM → limite de JANELA. Assunto raro no treino → DOMÍNIO.", x: "Não confunda janela (falta informação na conversa) com domínio (o modelo nunca viu o assunto o bastante)." },
      { f: "O CICLO DE ITERAÇÃO (3 passos) e o diagnóstico por sintoma", b: "<b>1 Produzir</b> (montar o contexto, receber o 1º resultado) → <b>2 Avaliar</b> (comparar com critérios <b>escritos ANTES</b> de ler a resposta) → <b>3 Diagnosticar e revisar</b> (achar o componente que explica a falha; mudar <b>UM por vez</b>).<br>Sintoma → componente:<br>• longo demais / trouxe algo proibido → <b>Restrições</b><br>• bem escrito mas responde outra pergunta → <b>Objetivo</b><br>• correto mas soa estranho para quem recebe → <b>Papel</b><br>• conteúdo certo na forma errada → <b>Formato</b>", p: "O caso descreve o defeito do resultado? Mapeie o defeito ao componente.", x: "Mudar vários componentes de uma vez impede saber o que explicou a melhora." },
      { f: "'Tentar de novo' × ITERAR. A IA corrige a si mesma?", b: "<b>Tentar de novo:</b> reescrever por intuição, sem saber o que falhou. <b>Iterar:</b> conferir com critério e localizar a falha antes de mudar.<br><b>A IA não corrige sozinha:</b> sem critério de fora, o acerto pode cair (1.319 problemas de matemática: 95,5% → 89,0% após duas revisões; Huang et al., 2024). O ganho aparece quando o julgamento vem de <b>fora</b> do modelo.<br><b>Ficha de quatro linhas:</b> contexto inicial, resultado, diagnóstico, contexto revisado.", x: "Pedir 'revise sua resposta' à mesma ferramenta não é conferência." }
    ],
    caso: {
      e: "Rita, estagiária de Recursos Humanos, escreve: 'Faça um comunicado sobre a escala de feriados de dezembro'. Volta um texto de 4 parágrafos, tom de diretoria e datas de folga erradas. A escala real estava numa planilha que ela não colou. Que conceitos explicam e como planejar a próxima rodada?",
      r: "<b>Quatro componentes:</b> 'faça um comunicado' só diz a forma; faltam Objetivo, Papel (quem escreve, para quem) e Restrições que se conferem (ex.: limite de linhas).<br><b>Janela de contexto:</b> as datas não estavam na janela; a ferramenta preencheu a lacuna com o que é provável.<br><b>Ciclo:</b> antes da próxima rodada, escrever os critérios que vai conferir; depois de ler, revisar o componente que explica cada falha."
    }
  },

  /* ============================ Q5 ============================ */
  {
    n: 5, titulo: "IA na prática acadêmica: como saber se está certo", etapa: "JULGAR",
    pergunta: "Como saber se o que a ferramenta entregou está certo?",
    eixos: [
      { n: "1 BUSCAR FONTES", c: "Base acadêmica × modelo • Lista vazia é informação • Rastrear até o trecho", q: "A ferramenta procurou ou gerou o texto?" },
      { n: "2 LER PRIMEIRO", c: "Manual antes de IA • Leitura mediada • Terceirização da leitura", q: "O que você registrou antes de abrir a ferramenta?" },
      { n: "3 CONFERIR REFERÊNCIAS", c: "Quatro erros na citação • Título × texto citado", q: "Você abriu o texto citado?" },
      { n: "4 JULGAR SÍNTESES", c: "Conclusão esticada • Três verificações • Ordem da conferência", q: "A síntese responde à sua pergunta?" }
    ],
    cartas: [
      { f: "Base acadêmica × modelo de linguagem para BUSCAR fontes. O que significa 'lista vazia'?", b: "SciELO, Google Acadêmico e Semantic Scholar <b>procuram em um índice</b> e devolvem o que existe. <b>Lista vazia também é informação:</b> naquele índice, com aqueles termos, não há resultado.<br>O modelo reproduz com facilidade o <b>formato</b> de uma referência, mas <b>formato correto não prova que o artigo existe</b>.", x: "Nunca trate 'referência bem formatada' como evidência de existência." },
      { f: "O que é RASTREAR?", b: "Percorrer o <b>caminho de volta</b>: da afirmação do seu trabalho até o <b>trecho do texto que a sustenta</b>. Resposta que indica a página facilita, mas o trecho ainda precisa ser conferido." },
      { f: "Leitura MEDIADA × TERCEIRIZADA", b: "<b>Mediada:</b> você lê, <b>registra o que entendeu</b> e só depois usa a ferramenta.<br><b>Terceirizada:</b> a síntese da ferramenta <b>ocupa o lugar da sua leitura</b>." },
      { f: "O protocolo MANUAL ANTES DE IA (3 etapas)", b: "<b>1 Ler e registrar:</b> ler e escrever o que entendeu, sem a ferramenta (3 ideias principais com a página + 2 perguntas em aberto).<br><b>2 Auditar o registro:</b> entregar à ferramenta <b>só o seu registro, sem o artigo</b>, para apontar o que ficou frágil; cada apontamento é conferido no texto.<br><b>3 Comparar leituras:</b> confrontar seu registro com o de outra pessoa que leu o mesmo texto.<br><b>A ordem é o método:</b> é o modo Centauro aplicado à leitura.", p: "Na etapa 2 a ferramenta só tem o seu registro; o texto original está fora do alcance dela." },
      { f: "Os 4 ERROS NA CITAÇÃO e de qual erro do modelo vem cada um", b: "<b>Referência fabricada</b> ← alucinação factual. A busca por título/autor/periódico não acha nada.<br><b>Erro substantivo</b> ← coerência sem verdade. A obra existe e os dados conferem, mas o texto <b>não diz</b> o que a citação afirma.<br><b>Generalização sem ressalva</b> ← ausência de contexto. Some o recorte do estudo (quem, onde, quando).<br><b>Inversão da posição do autor</b> ← viés de corpus. O autor apresenta a ideia para <b>discordar</b>, e a citação atribui a ideia a ele.", p: "Conferir só o título revela apenas a fabricada. Os outros três só aparecem ao abrir o texto e ler o trecho E o parágrafo em volta.", x: "Referência que existe, com autor, ano e periódico corretos, ainda pode estar errada no seu trabalho." },
      { f: "CONCLUSÃO ESTICADA e as TRÊS VERIFICAÇÕES de uma síntese", b: "<b>Conclusão esticada:</b> a síntese traz conclusão <b>mais ampla</b> do que o estudo permite. Em 4.900 resumos científicos, modelos tiveram chance quase 5x maior que especialistas; pedir 'sem imprecisões' quase dobrou essa chance (Peters e Chin-Yee, 2025).<br><b>Factual:</b> os dados conferem com a fonte?<br><b>De raciocínio:</b> a conclusão se sustenta?<br><b>De adequação:</b> o resultado responde à <b>pergunta que você fez</b>?", p: "Seis parágrafos corretos sobre o tema, mas nenhuma frase sobre o efeito pedido → falha na adequação (vagueza confortável).", x: "Repetir o pedido à mesma ferramenta NÃO substitui conferir na fonte." },
      { f: "ORDEM DA CONFERÊNCIA: tempo curto, muitas afirmações, confere só uma. Por qual começar?", b: "Use os critérios da Q3, ajustados: <b>verificabilidade</b> agora inclui uma condição prática (<b>conseguir abrir a fonte hoje</b>) e a <b>raridade</b> dá lugar à <b>consequência</b>: o que acontece no meu trabalho se esta afirmação estiver errada?<br>Começa pela afirmação de maior consequência que você consegue conferir." }
    ],
    caso: {
      e: "Paulo anexou um artigo e perguntou à ferramenta o que ele conclui sobre o efeito das aulas gravadas na evasão. Recebeu seis parágrafos corretos sobre o tema, sem nenhuma frase sobre esse efeito. Que verificação a síntese não passa?",
      r: "A de <b>adequação</b>: dados e raciocínio podem estar certos, e a síntese não responde à pergunta. É a <b>vagueza confortável</b> (Q2) dentro de uma síntese. Abrir o artigo no trecho sobre evasão resolve mais do que pedir outro resumo."
    }
  },

  /* ============================ Q6 ============================ */
  {
    n: 6, titulo: "Ética como estrutura", etapa: "JULGAR",
    pergunta: "Um sistema que decide sobre pessoas é justo, e o que você assume quando uma ferramenta participa do seu trabalho?",
    eixos: [
      { n: "1 MEDIR", c: "Rótulo do treino • Medida indireta • Usuário e afetado • Dano sem má intenção", q: "O que o sistema mediu no lugar do que interessava?" },
      { n: "2 EXAMINAR O SISTEMA", c: "Bússola: Quem, Sabe, Responde, Custa • Resposta genérica × situada • Lacuna registrada", q: "A sua resposta serviria para qualquer sistema?" },
      { n: "3 DECLARAR O USO", c: "As duas metades da declaração • Responder pelo conteúdo • A mesma regra para quem ensina", q: "O que a ferramenta fez, e o que você conferiu?" },
      { n: "4 DECIDIR SOB TENSÃO", c: "Falha, problema estrutural, tensão • Piso e deliberação • Três lentes éticas • Recomendação forte", q: "Qual valor cedeu, e o que faria você mudar de ideia?" }
    ],
    cartas: [
      { f: "MEDIDA INDIRETA (proxy). Qual o caso do e-book?", b: "O que o sistema mede quando <b>o que interessa não pode ser medido diretamente</b>. Pode entrar pelo rótulo ou pelas informações de entrada.<br>Caso: sistema de hospitais dos Estados Unidos devia apontar quem precisava de cuidado, mas foi treinado para prever o <b>gasto com saúde</b>; pacientes negros precisavam estar mais doentes para receber a mesma pontuação (Obermeyer et al., 2019).", p: "Qualquer caso em que 'horas conectadas', 'gasto', 'cliques' substituem a necessidade real.", x: "A medida costuma ser escolhida por estar DISPONÍVEL, não por ser a certa." },
      { f: "USUÁRIO × AFETADO. E o 'dano sem má intenção'?", b: "<b>Usuário:</b> quem opera o sistema e decide o que fazer com o resultado. <b>Afetado:</b> quem recebe a decisão e quase nunca escolheu estar ali.<br>O dano acontece <b>sem que ninguém o queira</b> e <b>continua tendo responsáveis</b>: quem escolheu a medida, quem usou o resultado e quem deveria verificar quem ficou de fora.", x: "'Ninguém quis prejudicar' NÃO elimina a responsabilidade." },
      { f: "A BÚSSOLA DE DECISÃO ÉTICA: as 4 perguntas", b: "<b>QUEM</b> é afetado? (separa quem usa de quem recebe a decisão)<br><b>SABE:</b> as pessoas afetadas sabem que um algoritmo decide sobre elas, que critérios podem pedir e a quem?<br><b>RESPONDE:</b> quando o sistema erra, quem responde? (duas partes: ter para onde reclamar + haver alguém com poder de mudar a decisão)<br><b>CUSTA:</b> quanto custa manter em operação e quem paga? (território do centro de dados, quem prepara os dados, países que só usam modelos treinados fora)<br>A Bússola <b>não dá veredito</b>: organiza o que olhar antes de julgar.", p: "Associe: afetados = QUEM; transparência = SABE; reclamação/recurso = RESPONDE; água, energia, ghost work = CUSTA." },
      { f: "Resposta GENÉRICA × SITUADA. E 'lacuna registrada'?", b: "<b>Genérica:</b> serviria para qualquer sistema ('os candidatos à vaga'). <b>Situada:</b> só vale para aquele ('quem ficou no fim da lista e não sabe que a lista existe').<br><b>Lacuna registrada:</b> quando a documentação não informa, <b>registrar onde a informação acaba</b> faz parte da análise." },
      { f: "DECLARAÇÃO DE USO: as duas metades e o que 'Revisei tudo' não cumpre", b: "Informação, escrita no próprio trabalho, de que uma ferramenta de IA participou.<br><b>1ª metade:</b> qual ferramenta (nomeada) e para quê.<br><b>2ª metade:</b> o que você <b>conferiu</b>, em que parte do trabalho e <b>como</b>.<br>'Revisei tudo' <b>não cumpre</b> a segunda metade.<br>A ferramenta <b>não pode ser autora</b> porque não responde pelo trabalho (Committee on Publication Ethics, COPE, 2024; Conselho Nacional de Desenvolvimento Científico e Tecnológico, CNPq, 2026). Você responde pelo conteúdo final, inclusive pelos erros dela. Vale também para <b>quem ensina</b>.", x: "Declarar custa alguma confiança; ter o uso revelado por outra pessoa custa mais (Schilke e Reimann, 2025)." },
      { f: "FALHA DE IMPLEMENTAÇÃO × PROBLEMA ESTRUTURAL × TENSÃO ÉTICA", b: "<b>Falha de implementação:</b> vem de uma escolha de quem montou o sistema → a análise descreve <b>o ajuste</b>.<br><b>Problema estrutural:</b> vem dos dados do treino (viés algorítmico, Q1) → a análise descreve <b>a mudança nos dados</b>.<br><b>Tensão ética:</b> dois valores legítimos disputando o mesmo tempo ou dinheiro → a análise descreve <b>a escolha e o seu custo</b> (a água da jarra que não enche os dois copos).<br>Teste: se a análise já tem um culpado e uma solução simples, <b>ainda não chegou à tensão</b>.", p: "Pergunte: de onde vem o problema? Escolha de quem montou, dados do treino, ou dois valores bons que não cabem juntos?" },
      { f: "PISO e DELIBERAÇÃO. As TRÊS LENTES. RECOMENDAÇÃO FORTE.", b: "<b>Piso:</b> mínimo para cada lado. Decreto 11.034/2022: atendimento ao consumidor com canal aberto 24h <b>e</b> atendimento por uma pessoa por pelo menos 8h diárias. <b>Deliberação:</b> decisão com as razões apresentadas, que outra pessoa pode acompanhar e contestar.<br><b>Lentes:</b> Consequências (o que dá os melhores resultados?) • Deveres (quais as obrigações?) • Caráter (que tipo de profissional age assim?). Onde as três divergem existe uma escolha a fazer.<br><b>Recomendação forte:</b> (1) dar nome aos dois lados, (2) dizer qual cedeu, (3) dizer o que faria você mudar de ideia. A força está na justificativa que outro consegue acompanhar e conferir; <b>a firmeza do tom não conta</b>." }
    ],
    caso: {
      e: "Uma coordenação distribui vagas de tutoria extra por uma lista que prevê quantas horas cada estudante ficará conectado ao ambiente virtual: quem aparece com menos horas tem prioridade. Que conceitos ajudam a analisar?",
      r: "<b>Medir:</b> horas conectadas = <b>medida indireta</b> da necessidade de apoio; mede também acesso à internet e modo de estudar. Quem estuda sem conexão ganha prioridade sem precisar; quem passa horas conectado por ter dificuldade fica de fora.<br><b>Examinar:</b> a coordenação é a <b>usuária</b>; os afetados são esses dois grupos.<br><b>Dano sem má intenção:</b> ninguém quis prejudicar quem ficou de fora."
    }
  },

  /* ============================ Q7 ============================ */
  {
    n: 7, titulo: "Autoria assistida", etapa: "RESPONDER",
    pergunta: "O que faz o texto continuar sendo seu depois que a ferramenta passou por ele?",
    eixos: [
      { n: "1 APONTAR O PADRÃO", c: "Padrão • Três sinais • O sinal não diz quem escreveu • Programas detectores", q: "Esse trecho serviria para qualquer pessoa?" },
      { n: "2 DEFENDER A IDEIA", c: "Ideia emprestada × defendida • Ilusão de profundidade explicativa • Teste da defesa", q: "Por que isso funciona, e o que você responde a quem discorda?" },
      { n: "3 CONFERIR A REVISÃO", c: "Revisado × conferido • Três perguntas • Grau de certeza • Pedir dizendo onde olhar", q: "Revisado quer dizer certo?" },
      { n: "4 LOCALIZAR", c: "Declaração × registro por parágrafo • As quatro palavras • Plágio involuntário • Quem lê e age a partir do texto", q: "Em qual parágrafo a ferramenta entrou?" }
    ],
    cartas: [
      { f: "O que é PADRÃO e quais os 3 SINAIS?", b: "<b>Padrão:</b> o texto pronto <b>antes de existir o caso</b>, feito para servir a qualquer pessoa e situação. É a <b>voz padronizada</b> (Q2) num texto concreto.<br><b>Três sinais:</b> (1) palavra de estilo que se repete sem o assunto exigir (em 2024, 'delves' apareceu 28x mais que o esperado em resumos biomédicos); (2) <b>elogio vazio</b>, sem razão nem destinatário ('excelente em quê? relevante para quem?'); (3) <b>lista de três itens abstratos</b> no lugar de uma frase.", p: "'A sustentabilidade é um tema de grande relevância, que envolve consciência, responsabilidade e inovação.' = elogio vazio + lista de três abstratos." },
      { f: "O sinal prova que foi IA? E os PROGRAMAS DETECTORES?", b: "<b>Não.</b> O sinal <b>descreve o texto</b>, não diz quem escreveu. Uma pessoa também escreve com o padrão, por hábito ou pressa.<br><b>Detectores</b> medem o quanto a escolha de palavras é previsível. Em 2023, 7 programas apontaram como texto de máquina, em média, <b>mais de 61%</b> das redações de quem escreve inglês como segunda língua, contra cerca de <b>5%</b> de falantes nativos (Liang et al., 2023).", x: "Detector não é prova de autoria; erra mais com quem escreve em segunda língua." },
      { f: "O que é SEU no texto?", b: "O que só você poderia ter escrito: o <b>exemplo da sua experiência</b>, o <b>dado do seu lugar</b>, a <b>objeção que você respondeu</b> e a <b>escolha que você explica</b>." },
      { f: "IDEIA EMPRESTADA × DEFENDIDA. Ilusão de profundidade explicativa. TESTE DA DEFESA.", b: "<b>Emprestada:</b> você só explica repetindo a frase com outras palavras. <b>Defendida:</b> explica com uma <b>razão fora da frase</b> e mantém quando alguém discorda.<br><b>Ilusão de profundidade explicativa</b> (Rozenblit e Keil, 2002): ler uma frase clara dá a sensação de entender, e essa sensação engana.<br><b>Teste da defesa:</b> (1) <b>por que isso funciona?</b> (dado, observação, fonte, exemplo, mecanismo) (2) <b>se alguém discordar, o que você responde?</b><br>Sem razão: 3 caminhos honestos → apresentar como <b>hipótese</b>, <b>restringir</b> a afirmação ao que defende, ou <b>retirar</b> a ideia.", x: "Aceitar uma ideia da ferramenta é uso legítimo. O problema é não conseguir defendê-la." },
      { f: "REVISADO × CONFERIDO. As 3 perguntas. GRAU DE CERTEZA.", b: "<b>Revisado:</b> alguém fez correções. <b>Conferido:</b> você leu do começo ao fim para ver se ainda diz o que queria.<br><b>Três perguntas:</b> O que a ferramenta <b>corrigiu</b>? O que <b>deixou passar</b>? <b>Qual frase mudou de sentido</b>? (compare sua versão com a revisada, frase por frase).<br><b>Grau de certeza:</b> a correção pode trocar 'os resultados <b>sugerem</b> que <b>pode</b> reduzir' por 'os resultados <b>provam</b> que <b>reduz</b>'. Verbos (sugerir/provar) e palavras (todos/nenhum) mudam o que o texto afirma.", p: "Texto revisado sem erro de língua ainda pode estar errado: afirma mais do que os dados sustentam." },
      { f: "PEDIR DIZENDO ONDE OLHAR. Qual o resultado do estudo?", b: "Na correção de 30 redações em inglês: pedido simples achou <b>10%</b> dos erros; com <b>lista de tipos de erro</b>, <b>33%</b>; com lista <b>e exemplos</b>, <b>55%</b> (Luo et al., 2026).<br>Dizer onde olhar são as <b>Restrições</b> (Q4). <b>Conferir continua sendo sua tarefa.</b>" },
      { f: "DECLARAÇÃO × REGISTRO POR PARÁGRAFO. As 4 PALAVRAS.", b: "A declaração (Q6) vale para o <b>trabalho inteiro</b>. A pergunta 'em qual parágrafo a ferramenta entrou?' pede o <b>registro por parágrafo</b>: ao lado de cada um, uma palavra + o pedido feito (com data) + o motivo.<br><b>Meu:</b> a ferramenta não entrou (motivo opcional: o que só eu poderia ter escrito).<br><b>Aceito:</b> ela escreveu/revisou/sugeriu e ficou como veio (motivo: as 3 perguntas da conferência).<br><b>Modificado:</b> ela escreveu/revisou e eu mudei.<br><b>Recusado:</b> ela sugeriu e eu tirei (motivo: sinal do padrão ou erro encontrado).", p: "Beatriz: conclusão alterada para 'comprovam' → Modificado (voltou a frase original). Abertura com elogio vazio → Recusado." },
      { f: "Por que registrar NO MESMO DIA? Plágio involuntário, efeito ghostwriter, 'quem lê e age'", b: "<b>Plágio involuntário (criptomnésia):</b> a pessoa lembra a ideia e esquece de onde veio, sem intenção de copiar (McCabe et al., 2007).<br><b>Efeito ghostwriter:</b> quem não considerava seus os textos gerados deixou de declarar a ferramenta ao assinar (Draxler et al., 2024).<br><b>Quem lê e age a partir do texto:</b> é a pergunta <b>QUEM</b> da Bússola aplicada ao seu trabalho. Caso de Hong Kong (Q5): referências geradas e não declaradas levaram à retirada do artigo, e a consequência alcançou o professor que o assinava." }
    ],
    caso: {
      e: "Beatriz mediu o consumo de energia da biblioteca do polo por um mês e pediu à ferramenta que revisasse a conclusão. 'Os dados indicam que desligar os monitores no intervalo pode reduzir o consumo' voltou como 'os dados comprovam que desligar os monitores reduz o consumo'. A ferramenta sugeriu ainda a abertura: 'A sustentabilidade é um tema de grande relevância, que envolve consciência, responsabilidade e inovação.' O que fazer?",
      r: "<b>Conferir:</b> a correção mudou o grau de certeza; um mês numa biblioteca sustenta 'indicam' e 'pode reduzir'. Devolve a frase original.<br><b>Apontar o padrão:</b> a abertura tem elogio vazio e lista de três abstratos; serviria para qualquer relatório. O lugar dela é do dado que só Beatriz mediu.<br><b>Localizar:</b> no registro, a conclusão = <b>Modificado</b>; a abertura sugerida = <b>Recusado</b>, cada uma com seu motivo."
    }
  }
];

/* "Se o enunciado fala X, pense Y" — usado na folha final */
const GATILHOS = [
  ["Sistema que percebe, processa e age para um objetivo", "Agente racional (agir racionalmente)"],
  ["Conversa indistinguível de pessoa / manual de regras sem entender", "Turing (comportamento) / Quarto Chinês (compreensão)"],
  ["Exemplos com a resposta certa / recompensa e penalidade / sem gabarito", "Supervisionado / Por reforço / Não supervisionado"],
  ["Regras se…então / pesos de rede neural / conteúdo novo plausível", "Simbólica / Conexionista / Generativa"],
  ["Rotular dados, moderar conteúdo, pouca visibilidade", "Ghost work"],
  ["Custo que fica fora do preço e recai em terceiros", "Externalidade"],
  ["Parece natural, inevitável, ninguém questiona", "Naturalização (4 ilusões)"],
  ["Resultado pior para um grupo por causa dos dados de treino", "Viés algorítmico"],
  ["Mais tokens em português que em inglês", "Dicionário montado em inglês: custo e janela de contexto"],
  ["Gera a continuação mais provável, sem consultar fonte", "Modelo ≠ buscador; ninguém confere a verdade"],
  ["Número no resumo que não está no artigo", "Alucinação extrínseca"],
  ["Resumo contradiz o material fornecido", "Alucinação intrínseca"],
  ["Referência com autor, título e revista plausíveis, mas inexistente", "Alucinação factual (o blefe)"],
  ["Enfermeira = mulher, engenheiro = homem", "Viés de corpus"],
  ["Texto longo que não responde ('depende de vários fatores')", "Vagueza confortável"],
  ["Explicação convincente com definição errada", "Coerência sem verdade (sofisma)"],
  ["Resposta genérica a pergunta específica (hemisfério norte)", "Ausência de contexto"],
  ["Avaliadores humanos ordenam respostas", "RLHF (preferência ≠ verdade)"],
  ["Tarefa que 'sobra' do trabalho porque a IA assumiu e você delegou", "Competência em declínio"],
  ["Algo que você só precisa saber porque a IA existe (auditar, engenharia de contexto)", "Competência emergente"],
  ["Julgamento e responsabilidade que seguem com a pessoa", "Competência duradoura"],
  ["Dividiu o trabalho ANTES de abrir a ferramenta", "Centauro"],
  ["Trocas contínuas, foi decidindo no caminho", "Ciborgue"],
  ["Quem entrega responde (chatbot da Air Canada)", "Responsabilidade (Moffatt v. Air Canada)"],
  ["Norma local, recente, interna da instituição", "Raridade → conferir (zona de risco)"],
  ["Tom seguro e bem escrito", "NÃO indica acerto"],
  ["O que o modelo precisa saber e você não escreveu", "Limite de janela: fornecer o que falta"],
  ["Assunto raro no treino, resposta confiante", "Limite de domínio: tratar como hipótese, fonte primária"],
  ["Você não saberia perceber o erro", "Limite de verificação: critério verificável / outra fonte"],
  ["Resultado longo demais / trouxe o proibido", "Restrições"],
  ["Bem escrito, mas responde outra pergunta", "Objetivo"],
  ["Correto, mas soa estranho para quem recebe", "Papel"],
  ["Conteúdo certo na forma errada", "Formato"],
  ["Referência existe, mas o texto não diz o que a citação afirma", "Erro substantivo (coerência sem verdade)"],
  ["Autor apresenta a ideia para discordar, citação atribui a ele", "Inversão da posição do autor (viés de corpus)"],
  ["Síntese correta que não responde à sua pergunta", "Falha de adequação"],
  ["Sistema usa um substituto do que interessa (horas, gasto)", "Medida indireta (proxy)"],
  ["Quem opera × quem recebe a decisão", "Usuário × afetado"],
  ["Dois valores legítimos, um cede parte ao outro", "Tensão ética (nomear lados, qual cedeu, o que muda de ideia)"],
  ["'Revisei tudo'", "Não cumpre a 2ª metade da declaração de uso"],
  ["Elogio vazio, lista de três abstratos, palavra repetida", "Sinais do padrão (não provam quem escreveu)"],
  ["Só repete a frase com outras palavras", "Ideia emprestada (teste da defesa)"],
  ["'sugerem' virou 'provam'", "Mudança no grau de certeza: texto revisado ≠ conferido"],
  ["Meu / Aceito / Modificado / Recusado", "Registro por parágrafo"]
];
