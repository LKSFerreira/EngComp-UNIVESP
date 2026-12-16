/**
 * Questões de treino no estilo da prova (caso novo + 5 alternativas A–E).
 * Formato: { q: quinzena, tema, e: enunciado, certa: [texto, porquê], erradas: [[texto, porquê], x4], oficial?: true }
 * As alternativas são embaralhadas em tempo de execução (a certa NÃO fica sempre na mesma posição).
 * Tamanhos das alternativas foram balanceados de propósito: não adianta marcar "a mais comprida".
 * oficial: true = questão copiada do AVA (caderno conteudo_q3_m4.md, Gabarito Oficial).
 */

const QUESTOES = [
/* ============================== Q1 ============================== */
{ q: 1, tema: "Tipos de aprendizado",
  e: "Uma startup treina um sistema com 50 mil e-mails, cada um já marcado por funcionários como “urgente” ou “não urgente”. Depois do treino, o sistema classifica e-mails novos. Qual leitura descreve o tipo de aprendizado envolvido?",
  certa: ["Supervisionado, porque cada exemplo do treino veio acompanhado da resposta certa, marcada por pessoas.", "O critério é a informação recebida no treino: exemplos rotulados por pessoas = supervisionado (como estudar com gabarito)."],
  erradas: [
    ["Por reforço, porque o sistema continua melhorando conforme recebe novos e-mails e é corrigido pelos funcionários depois do treino.", "Reforço exige ação + recompensa/penalidade. Aqui o treino foi com exemplos já rotulados."],
    ["Não supervisionado, porque os funcionários não explicaram o motivo de cada marcação feita.", "Não supervisionado = SEM gabarito. Aqui há rótulo; o que falta é o motivo, e isso não muda o tipo."],
    ["Por reforço, porque os funcionários aprovavam as marcações que consideravam acertadas.", "Aprovar marcação não é recompensa por uma ação do sistema em um ambiente. O rótulo já veio pronto."],
    ["Simbólico, porque a decisão final segue regras definidas por especialistas da empresa.", "Simbólico é uma GERAÇÃO de IA (regras se…então), não um tipo de aprendizado. Aqui o sistema aprendeu com exemplos."]
  ] },
{ q: 1, tema: "Quatro paradigmas",
  e: "Uma equipe constrói um programa que percebe o trânsito em tempo real e escolhe, a cada instante, a rota que melhor atende ao objetivo definido: o menor tempo de viagem. Em qual paradigma de Russell e Norvig ele se enquadra?",
  certa: ["Agir racionalmente, pois é um agente que percebe o ambiente e escolhe a melhor ação para cumprir um objetivo.", "Agente racional = percebe, processa e age para um objetivo definido. É o paradigma que predomina na IA atual."],
  erradas: [
    ["Pensar racionalmente, pois aplica regras de lógica formal para chegar a uma conclusão correta.", "Pensar racionalmente é lógica formal / sistemas especialistas. O foco aqui é a AÇÃO que cumpre o objetivo."],
    ["Agir como humano, pois o programa se comporta de modo indistinguível de um motorista experiente, que também escolhe rotas olhando o trânsito.", "Agir como humano (Turing) mede se o comportamento é indistinguível de uma pessoa. O critério aqui é o objetivo, não imitar gente."],
    ["Pensar como humano, pois reproduz o modo como o cérebro de um motorista raciocina.", "Pensar como humano busca reproduzir o processo mental (ex.: primeiras redes neurais). Não é o caso."],
    ["Nenhum, porque o programa não passaria no Teste de Turing e, portanto, não seria IA.", "Passar no Teste de Turing é critério de UM paradigma (agir como humano). Não define o que é IA."]
  ] },
{ q: 1, tema: "Turing × Quarto Chinês",
  e: "Um chatbot responde em chinês com perfeição, apenas aplicando um enorme manual de correspondências, sem “entender” o idioma. Um crítico afirma que isso não demonstra inteligência de verdade. Qual conceito sustenta a crítica?",
  certa: ["O Quarto Chinês, de Searle: manipular símbolos seguindo regras pode dar respostas corretas sem compreensão.", "Searle (1980): quem segue um manual devolve respostas certas sem entender nenhuma. Manipular símbolos não prova compreensão."],
  erradas: [
    ["O Teste de Turing: se a conversa é indistinguível da de uma pessoa, a máquina deve ser considerada inteligente.", "Turing avalia SÓ o comportamento e levaria à conclusão oposta à do crítico."],
    ["O agente racional: o sistema só é inteligente se escolher a melhor ação para cumprir um objetivo.", "Agente racional é um paradigma de agir para cumprir objetivo; não trata da compreensão."],
    ["A caixa-preta: não se conhece o caminho entre a entrada e a saída, então não se pode julgar.", "Caixa-preta fala de explicabilidade da decisão, não de compreender ou não o idioma."],
    ["A externalidade: o custo real do chatbot recai sobre outras pessoas e sobre o ambiente.", "Externalidade é conceito de custo fora do preço. Não tem relação com o argumento."]
  ] },
{ q: 1, tema: "Treinamento × inferência",
  e: "Uma empresa diz que seu assistente é “sustentável” porque o modelo foi treinado uma única vez. O assistente recebe 20 milhões de consultas por dia. Que ponto o argumento deixa de fora?",
  certa: ["Cada consulta é uma inferência com consumo pequeno, mas repetida milhões de vezes, e o total soma todos os usos.", "Treinamento: acontece uma vez e concentra consumo alto. Inferência: cada uso é pequeno, mas se repete milhões de vezes por dia."],
  erradas: [
    ["A inferência não consome energia, só o treinamento consome, então o argumento da empresa está correto.", "Inferência consome, sim: cada uso do modelo já treinado é processado em centro de dados."],
    ["O consumo do treinamento é irrelevante, porque ocorre uma só vez, fora dos centros de dados, e portanto não pesa na conta final de energia.", "O treinamento também roda em centros de dados e concentra alto consumo."],
    ["A nuvem não tem local físico, então o custo de energia some quando o serviço é hospedado online.", "É o mito da imaterialidade: a IA depende de mineração, fábricas e centros de dados que gastam energia e água."],
    ["O número de consultas só importa para o custo se os usuários pagarem diretamente pelo serviço.", "O consumo existe quer o usuário pague ou não; é justamente uma externalidade."]
  ] },
{ q: 1, tema: "Ilusões da naturalização",
  e: "Uma triagem automática de currículos aprova proporcionalmente menos candidatas mulheres. A empresa responde: “é uma máquina, então é imparcial”. Qual ilusão está em jogo e qual é o mecanismo do problema?",
  certa: ["Neutralidade: o sistema herda as desigualdades presentes nos dados de treino, o que é viés algorítmico.", "Ilusão da neutralidade (“por ser máquina, é imparcial”). A realidade: resultados mais favoráveis a certos grupos, herdados dos dados (ex.: Amazon, Dastin 2018)."],
  erradas: [
    ["Confiabilidade: a ferramenta gera o texto mais plausível, que pode ser falso, e por isso rejeita pessoas.", "Confiabilidade trata de plausível ≠ verdadeiro. O enunciado traz a alegação de imparcialidade."],
    ["Gratuidade: o uso parece não ter custo, mas há consumo de energia, água e trabalho humano.", "Gratuidade é sobre custo oculto. A fala da empresa é sobre imparcialidade."],
    ["Neutralidade: o problema é só de implementação e some quando se troca a equipe que programou.", "Quando o viés vem dos dados do treino, é problema estrutural; trocar quem programou não muda os dados."],
    ["Universalidade: o sistema funciona melhor em inglês, por isso falha com candidatas brasileiras.", "A fala da empresa (“é imparcial”) é a ilusão da neutralidade, não da universalidade."]
  ] },

/* ============================== Q2 ============================== */
{ q: 2, tema: "Tokens e português",
  e: "Um estudante percebe que a mesma pergunta, escrita em português, ocupa mais espaço na janela de contexto e custa mais para processar do que a versão em inglês. Qual explicação corresponde ao que a quinzena apresentou?",
  certa: ["O dicionário de tokens foi montado principalmente com textos em inglês, então o português é cortado em mais pedaços.", "Mesma frase: 6 tokens em inglês e 10 em português no tokenizador do GPT-4. Mais tokens = mais custo e mais janela ocupada."],
  erradas: [
    ["O português tem mais palavras que o inglês, e o modelo cobra e processa por número de palavras.", "O modelo opera com TOKENS, não com palavras."],
    ["O modelo traduz internamente cada pergunta para o inglês e depois a traduz de volta ao português, o que duplica o trabalho e o custo.", "Não é um passo de tradução; é a forma como o dicionário de tokens corta o texto."],
    ["A temperatura é maior em português, e isso aumenta o número de tokens produzidos na resposta.", "Temperatura regula o sorteio do próximo token; não define quantos tokens a pergunta gasta."],
    ["O mecanismo de atenção só funciona bem com frases curtas e por isso fragmenta o português.", "Atenção pesa relações entre tokens; quem corta o texto é a tokenização."]
  ] },
{ q: 2, tema: "Temperatura",
  e: "Uma equipe faz a mesma pergunta dez vezes. Na configuração A, as respostas são quase idênticas; na B, variam bastante. Qual configuração tem a temperatura mais baixa, e por quê?",
  certa: ["A, pois com temperatura baixa a chance se concentra nas opções mais prováveis e as respostas variam pouco.", "Temperatura baixa concentra a distribuição (ex.: 85% numa opção). Alta espalha."],
  erradas: [
    ["B, pois com temperatura baixa a probabilidade se espalha entre mais opções de próximo token.", "É o inverso: espalhar a probabilidade é o efeito da temperatura ALTA."],
    ["A, pois com temperatura baixa o modelo consulta fontes externas, o que estabiliza as respostas.", "O modelo não consulta fonte alguma; só muda a distribuição de probabilidade."],
    ["B, pois com temperatura baixa o modelo fica mais criativo e confere cada resposta antes de enviar.", "Em nenhuma etapa o modelo confere se a frase é verdadeira."],
    ["Nenhuma, pois a temperatura não altera a distribuição de probabilidade e só muda o tamanho da resposta.", "Temperatura é exatamente o parâmetro que ajusta a distribuição."]
  ] },
{ q: 2, tema: "Alucinação intrínseca × extrínseca",
  e: "Uma estudante anexa um artigo e pede um resumo. O resumo traz uma frase que afirma o oposto do que o artigo diz sobre o método usado. Que tipo de alucinação aparece?",
  certa: ["Intrínseca, porque o texto gerado contradiz o material fornecido como base.", "Intrínseca = contradiz o material fornecido. Extrínseca = acrescenta algo que não está nele."],
  erradas: [
    ["Extrínseca, porque o modelo acrescentou uma informação que não está no artigo e não pode ser conferida nele.", "Isso descreve o “número que não aparece no artigo”. Aqui a frase contradiz o que o artigo diz."],
    ["Viés de corpus, porque o modelo repetiu padrões do conjunto de treino como se fossem o normal.", "Viés de corpus é repetir padrões do treino (ex.: enfermeira = mulher). Não explica contradizer o artigo anexado."],
    ["Mentira deliberada, porque o modelo percebeu a contradição e escolheu distorcer o artigo.", "O modelo não mente: mentir exige intenção. A alucinação é estrutural."],
    ["Ausência de contexto, porque o modelo respondeu à versão genérica de uma pergunta específica.", "Ausência de contexto é responder ao caso genérico sem saber quem pergunta/onde. Aqui o material foi fornecido."]
  ] },
{ q: 2, tema: "Cinco tipos de erro",
  e: "Perguntado sobre o prazo para trancar a matrícula em uma universidade, um assistente responde: “Depende de vários fatores, como o curso e a situação do estudante; é importante consultar as normas”. Nenhuma informação concreta é dada. Que tipo de erro é esse?",
  certa: ["Vagueza confortável (a evasão): o texto parece dizer muito e não se compromete com nenhuma resposta.", "Vagueza confortável = a evasão. Exemplo do próprio e-book: “depende de vários fatores” para o prazo de trancamento."],
  erradas: [
    ["Alucinação factual (o blefe): o assistente afirma com segurança uma data que é falsa.", "No blefe, há um dado falso afirmado com segurança. Aqui nenhum dado foi afirmado."],
    ["Coerência sem verdade (o sofisma): o texto é bem estruturado, mas o conteúdo é falso ou distorcido.", "No sofisma o conteúdo existe e está errado. Aqui não há conteúdo concreto."],
    ["Viés de corpus (o preconceito automático): o modelo repete padrões do treino sem avaliar se são justos.", "Nada na resposta reproduz um padrão social do treino."],
    ["Ausência de contexto (a generalização): o assistente aplicou uma regra de outro lugar à pergunta.", "Na generalização há uma resposta concreta, mas para a versão genérica (ex.: calendário do hemisfério norte). Aqui não há resposta alguma."]
  ] },
{ q: 2, tema: "RLHF",
  e: "Um colega afirma: “o assistente é cordial e segue instruções porque o pré-treino já o ensinou isso”. Qual correção está de acordo com a quinzena?",
  certa: ["Só com pré-treino o modelo completa frases com fluência; o tom vem de ajustes posteriores, como o RLHF (aprendizado por reforço a partir de avaliações humanas), com avaliadores humanos.", "Pré-treino = prever o próximo token. O RLHF (geração, comparação, modelo de recompensa, ajuste) incorpora a preferência humana."],
  erradas: [
    ["Está certo, pois o pré-treino já ensina o modelo a distinguir uma resposta útil de uma apenas provável.", "O modelo só pré-treinado não segue instruções nem distingue útil de provável."],
    ["O tom vem do mecanismo de atenção, que mede se a resposta vai agradar a pessoa que perguntou.", "Atenção pesa relações entre tokens; não mede agrado."],
    ["O RLHF ensina o modelo a conferir a verdade de cada resposta antes de enviá-la à pessoa.", "O RLHF aprende o que avaliadores PREFERIRAM, e preferência nem sempre coincide com a verdade."],
    ["O RLHF é feito pelo próprio modelo, sem participação de pessoas, o que evita qualquer preferência humana e garante respostas neutras e verdadeiras.", "Há avaliadores humanos ordenando respostas (ghost work), segundo critérios da empresa."]
  ] },

/* ============================== Q3 ============================== */
{ q: 3, tema: "Taxonomia Bailey", oficial: true,
  e: "Uma profissional de um laboratório de análises descreve como o trabalho dela mudou em dois anos. Antes, boa parte do turno era ocupada transferindo resultados de exames de um sistema para outro, campo por campo. Um programa passou a fazer essa transferência sozinho. Ela sempre explicou resultados a pacientes e a médicos quando eles perguntavam. Agora faz isso várias vezes por dia, porque o sistema assinala automaticamente os valores fora do padrão e as pessoas querem entender o que aquilo significa no caso delas. Considerando a taxonomia (Enduring, Evolving, Emerging, Diminishing), identifique a leitura que corresponde às duas competências descritas.",
  certa: ["Transferir resultados entre sistemas é Diminishing, e explicar um resultado a quem depende dele é Enduring.", "Transferir ocupa cada vez menos tempo porque a máquina executa (Diminishing). Explicar a um paciente exige julgamento e responsabilidade humana indelegável (Enduring)."],
  erradas: [
    ["As duas competências descritas são Evolving, porque as duas continuam sendo realizadas por outro caminho.", "A transferência foi totalmente assumida pelo programa: é Diminishing, não Evolving."],
    ["Transferir resultados é Evolving, e explicar um resultado é Diminishing, porque o sistema já assinala o padrão.", "Assinalar um valor é execução mecânica; explicar o significado exige julgamento, e a demanda cresceu."],
    ["Transferir resultados é Enduring, porque alguém confere a transferência, e explicar um resultado é Evolving.", "Conferência pontual não devolve o tempo de digitação. Enduring é reservada ao julgamento com responsabilidade."],
    ["Transferir resultados é Diminishing, e explicar um resultado é Emerging, porque a demanda cresceu com o programa.", "Emerging é o que passou a existir por causa da IA. Explicar exames já existia antes."]
  ] },
{ q: 3, tema: "Centauro × Ciborgue", oficial: true,
  e: "Duas pessoas precisam entregar o mesmo tipo de relatório de estágio. A primeira define antes o que vai pedir, envia uma solicitação com o contexto completo, recebe um rascunho, confere os dados contra o relatório da empresa e reescreve as partes que dependem da experiência dela. A segunda abre a conversa sem um plano e vai construindo o texto junto com a ferramenta, ao longo de umas quarenta trocas, até chegar a algo que lhe agrade. Identifique o que distingue os dois modos de trabalho apresentados.",
  certa: ["A primeira dividiu a tarefa antes de começar e delegou uma parte delimitada, e a segunda construiu junto com a ferramenta.", "Centauro = divisão decidida ANTES (preserva a auditabilidade). Ciborgue = co-construção em fluxo contínuo (Dell'Acqua et al.)."],
  erradas: [
    ["A diferença está na qualidade do texto final, que tende a ser maior quando a divisão é feita antes.", "A qualidade depende do encaixe da tarefa; exploratória pode render mais em construção conjunta."],
    ["A diferença está no número de consultas feitas à ferramenta, que é o que define cada um dos dois modos.", "O número de trocas é consequência, não a definição."],
    ["A diferença está na verificação do resultado ao final do trabalho, que é o que define cada um dos modos.", "Verificar é dever em ambos os modos."],
    ["A diferença está no tempo gasto até a entrega, que é o que separa um modo de trabalho do outro.", "O tempo varia com a complexidade da tarefa e não define os modos."]
  ] },
{ q: 3, tema: "Quando conferir um resultado", oficial: true,
  e: "Um estudante faz dois pedidos a uma ferramenta de IA na mesma conversa. Primeiro, uma explicação sobre o que são juros compostos. Depois, o prazo de recurso previsto no regulamento acadêmico da própria universidade, aprovado neste semestre. As duas respostas chegam bem escritas, no mesmo tom seguro, sem qualquer sinal de dúvida. Identifique a leitura dessas duas respostas que corresponde ao que a quinzena apresentou.",
  certa: ["A segunda resposta pede conferência antes do uso, porque trata de norma local e recente, e o tom pesa pouco.", "O acerto acompanha a frequência com que o dado apareceu no treino (Kandpal et al.). Dado local e recente cai na zona de raridade."],
  erradas: [
    ["As duas respostas pedem a mesma desconfiança, porque a chance de erro se distribui de modo uniforme.", "A fronteira da IA é irregular; o esforço deve ir onde o risco mora."],
    ["A primeira resposta pede mais conferência, porque envolve cálculo, e o cálculo é onde esses sistemas falham.", "Juros compostos é tema de altíssima frequência no pré-treino."],
    ["As duas respostas dispensam conferência, porque a redação cuidadosa indica que a ferramenta encontrou base.", "Forma não é garantia de conteúdo. O caso Air Canada mostra erro com linguagem perfeita."],
    ["A segunda resposta dispensa conferência, porque regulamentos são textos e esses sistemas lidam bem com texto.", "Ser texto não torna o documento público ou indexado; um regulamento deste semestre quase certamente ficou fora do treino."]
  ] },
{ q: 3, tema: "Perguntas de divisão (antes de começar)",
  e: "Uma estudante precisa resolver a lista de exercícios que serve de treino para a prova presencial, individual e sem consulta. Ela pensa em pedir à IA as soluções prontas. Qual pergunta pesa mais nessa decisão e que modo ela indica?",
  certa: ["Ganho de aprendizado: resolver sozinha fixa o conteúdo cobrado na prova, o que indica Centauro e IA só para conferir depois.", "Se fazer sozinho é o mecanismo que fixa o conteúdo, delegar entrega a lista pronta mas deixa sem o domínio para a prova."],
  erradas: [
    ["Auditabilidade: ela não conseguiria mostrar ao professor de onde veio cada solução, então o indicado é Ciborgue, que dispensa registrar a origem de cada parte.", "Auditabilidade fraca puxaria para Centauro, não Ciborgue; e o ponto decisivo aqui é o aprendizado."],
    ["Raridade: a lista envolve dado local e recente da universidade, então o indicado é Ciborgue.", "Raridade é pergunta do momento DEPOIS (conferir o resultado), não da divisão do trabalho."],
    ["Verificabilidade: ela não tem base para perceber erros nas soluções, então o indicado é Ciborgue.", "Verificabilidade também é pergunta do momento de conferir. E não leva a Ciborgue."],
    ["Criticidade: um erro na lista formativa teria consequência séria, então o indicado é Ciborgue.", "Lista formativa tem criticidade baixa; e criticidade alta empurraria para Centauro, não Ciborgue."]
  ] },
{ q: 3, tema: "Custo do uso",
  e: "Um grupo planeja gerar 2.000 imagens para um trabalho; outro vai classificar 2.000 textos. Ambos pretendem “pedir uns ajustes” várias vezes. Qual afirmação sobre consumo de energia se sustenta, com base nas medições em modelos abertos de laboratório?",
  certa: ["Gerar imagem gasta muito mais por uso do que classificar texto, e o total cresce com o número de repetições e de idas e voltas.", "Por mil usos: classificar 0,002 kWh; gerar texto 0,047; gerar imagem 2,907. Consumo total = custo de cada uso × número de vezes."],
  erradas: [
    ["O consumo depende só do tamanho do modelo, não do tipo de tarefa nem de quantas vezes ela se repete.", "O tipo de tarefa e a repetição pesam muito."],
    ["Como cada uso consome pouco, o total é desprezível mesmo com milhares de repetições e ajustes.", "É justamente o efeito de multiplicação que torna o total relevante."],
    ["Gerar imagem e classificar texto gastam praticamente a mesma energia, pois usam a mesma infraestrutura.", "A diferença medida é de ordem de grandeza (cerca de 130 cargas de celular × um décimo)."],
    ["O valor medido em laboratório vale exatamente igual para qualquer serviço comercial, sem ressalva alguma.", "Modelos abertos em laboratório servem para comparar tarefas; o valor absoluto de um serviço comercial depende do escopo."]
  ] },

/* ============================== Q4 ============================== */
{ q: 4, tema: "Três limites: janela",
  e: "Rita escreve à ferramenta: “Faça um comunicado sobre a escala de feriados de dezembro”. A escala real está numa planilha que ela não colou na conversa. O texto volta com datas de folga que não correspondem à escala. Qual limite explica o resultado?",
  certa: ["Limite de janela: a informação decisiva não estava na conversa, e fornecê-la agora resolveria o problema.", "Teste: se eu fornecesse agora a informação que falta, resolveria? SIM → limite de janela."],
  erradas: [
    ["Limite de domínio: o assunto aparece pouco nos textos de treino, e o modelo respondeu com a mesma segurança.", "Fornecer a escala resolveria; então não é raridade no treino."],
    ["Limite de verificação: Rita não tem conhecimento para perceber que as datas estão erradas.", "Rita tem a planilha e sabe a escala. A questão é o que faltou na janela."],
    ["Falha no componente Papel: o tom de diretoria é a causa direta das datas de folga erradas.", "Papel ajusta tom e vocabulário; não produz dados corretos."],
    ["Alucinação intrínseca: o texto contradisse um material que Rita havia fornecido como base.", "Rita não forneceu material algum. Faltou informação, não houve contradição de anexo."]
  ] },
{ q: 4, tema: "Quatro componentes",
  e: "O resultado de um pedido voltou bem escrito e sem erros de fato, mas trata de outra coisa: a pessoa queria avisar a mudança de data de uma reunião e o texto fala da importância da pontualidade. Onde procurar primeiro a falha na instrução?",
  certa: ["No Objetivo: não ficou escrito para que serve o texto nem o efeito que ele precisa ter.", "Sintoma “bem escrito, mas responde a outra pergunta” → Objetivo."],
  erradas: [
    ["No Formato: o texto precisa de uma estrutura diferente para que o assunto certo apareça.", "Formato é como o texto se apresenta. O defeito aqui é de assunto/efeito."],
    ["No Papel: o texto soa estranho para quem recebe e por isso falou de outro assunto.", "Papel entra quando o conteúdo está certo e o tom soa estranho."],
    ["Nas Restrições: o texto trouxe algo que tinha sido proibido na instrução.", "Restrições entram quando veio algo proibido ou longo demais."],
    ["Na janela: o texto deveria ser mais longo para conseguir incluir a informação da nova data.", "O problema não é tamanho; é o propósito não declarado."]
  ] },
{ q: 4, tema: "Instrução verificável",
  e: "Uma equipe precisa escrever restrições que qualquer pessoa consiga conferir olhando o resultado, sem discussão. Qual conjunto cumpre isso?",
  certa: ["“No máximo cinco linhas” e “sem as palavras urgente e imediatamente”.", "Instrução verificável = exigência conferida olhando o resultado: limite numérico e lista de palavras proibidas."],
  erradas: [
    ["“Seja breve” e “evite um tom alarmista” em todas as frases do aviso.", "“Breve” e “alarmista” dependem de interpretação."],
    ["“Escreva de forma clara, objetiva e profissional” para o grupo de trabalho.", "Três adjetivos subjetivos; ninguém confere sem discutir."],
    ["“Evite exageros” e “mantenha um tom adequado ao público” que receberá o aviso.", "“Exagero” e “adequado” não têm critério objetivo."],
    ["“Faça um texto curto, sem alarmismo e com bom senso” na hora de comunicar.", "Curto, alarmismo e bom senso: nenhum é conferível de forma objetiva."]
  ] },
{ q: 4, tema: "Ciclo de iteração",
  e: "Após um resultado ruim, um estudante reescreve o pedido inteiro mudando, de uma vez, Papel, Objetivo, Formato e Restrições. O resultado melhora. Qual crítica à forma como ele iterou é adequada?",
  certa: ["Mudou vários componentes ao mesmo tempo, então não sabe qual explicou a melhora nem o que costuma deixar de fora.", "O ciclo pede: critérios escritos antes, achar o componente que explica a falha e mudar um por vez."],
  erradas: [
    ["Nenhuma: se o resultado melhorou, o método funcionou e o diagnóstico passa a ser dispensável.", "Melhorar sem saber por quê é “tentar de novo”, não iterar."],
    ["Deveria ter pedido à própria ferramenta que revisasse a sua resposta até ficar boa.", "Sem critério de fora, a auto-revisão pode piorar (95,5% → 89,0%)."],
    ["Deveria ter mudado apenas o Papel, que é o componente que mais pesa no resultado.", "Objetivo e Restrições pesam mais; Papel ajusta o que já está de pé."],
    ["Deveria ter aberto uma conversa nova e colado o pedido, pois a janela é limpa a cada resposta.", "A janela inclui o histórico da conversa; o problema não é a janela, é o método."]
  ] },
{ q: 4, tema: "Limites de domínio e de verificação",
  e: "Um estudante pergunta o número de um artigo de lei pouco citado e recebe uma resposta firme e detalhada. Ele não conhece o tema e não saberia perceber um erro. Qual leitura e qual providência correspondem à quinzena?",
  certa: ["Há limite de domínio e de verificação: tratar como hipótese e conferir na fonte primária.", "Assunto raro no treino (domínio) + falta de base para notar o erro (verificação) → hipótese + fonte primária."],
  erradas: [
    ["Há limite de janela: colar mais texto de conversas anteriores resolve o problema de imediato.", "Conversa nova começa sem histórico, e o problema não é falta de informação na janela."],
    ["Há apenas limite de domínio: pedir à ferramenta que confirme a própria resposta já basta.", "Repetir o pedido à mesma ferramenta não substitui a conferência na fonte."],
    ["Há apenas limite de verificação: aumentar a temperatura da ferramenta reduz o risco de erro.", "Temperatura regula variação, não verdade; e nas plataformas gerais nem aparece para o usuário."],
    ["Não há limite algum: a resposta firme e detalhada indica que o assunto está bem representado.", "O tom confiante não indica acerto."]
  ] },

/* ============================== Q5 ============================== */
{ q: 5, tema: "Buscar fontes",
  e: "Um estudante busca no SciELO, com termos precisos, e a lista vem vazia. No mesmo tema, um assistente de IA lista cinco artigos com autores, ano e periódico. Qual leitura é correta?",
  certa: ["A lista vazia é informação sobre aquele índice e aqueles termos, e os cinco artigos precisam ser localizados na fonte antes de citar.", "Base acadêmica devolve o que existe. Referência bem formatada gerada por modelo não prova que o artigo existe."],
  erradas: [
    ["O assistente é mais completo que o SciELO, portanto os cinco artigos existem, pois trazem autores, ano e periódico no formato correto, e podem ser citados.", "O modelo reproduz o formato; não procura em índice."],
    ["A lista vazia indica falha da busca, e a base deve ser descartada em favor do assistente.", "Lista vazia é resultado legítimo da busca."],
    ["Se os autores forem conhecidos na área, os artigos podem ser citados sem nenhuma conferência.", "Autores conhecidos + revista real e artigo inexistente é o exemplo do e-book."],
    ["A lista vazia prova que o tema ainda não foi estudado em nenhuma parte da literatura.", "Só diz que naquele índice, com aqueles termos, não há resultado."]
  ] },
{ q: 5, tema: "Quatro erros na citação",
  e: "Uma orientanda escreve: “Segundo Silva (2021), o ensino remoto reduz a evasão”. O artigo existe e autor, ano e periódico conferem. Ao ler o parágrafo, ela vê que Silva apresenta essa ideia apenas para refutá-la. Qual erro de citação ocorreu?",
  certa: ["Inversão da posição do autor: a citação atribui a Silva uma ideia que ele apresentou para discordar dela.", "Vem do viés de corpus. Só aparece ao ler o trecho e o parágrafo em volta."],
  erradas: [
    ["Referência fabricada: a busca por título, autor e periódico não encontra obra alguma.", "Aqui a obra existe e os dados conferem."],
    ["Generalização sem ressalva: o recorte do estudo (quem foi estudado, onde e quando) foi apagado na citação, e o autor passou a falar de todos.", "O problema é a posição do autor, não o recorte do estudo."],
    ["Conclusão esticada: a síntese afirma algo mais amplo do que o estudo permite.", "Conclusão esticada é problema de síntese, não um dos quatro erros de citação."],
    ["Erro substantivo: o autor concorda com a ideia, mas os números citados estão trocados.", "Aqui o autor discorda; o erro está em atribuir a ele a posição oposta."]
  ] },
{ q: 5, tema: "Leitura mediada × terceirizada",
  e: "Daniel cola o artigo inteiro e pede “resuma em três ideias”. Ana lê o artigo, escreve três ideias com a página e duas dúvidas, e envia à ferramenta apenas esse registro, sem o artigo, para apontar o que está frágil; depois confere cada apontamento no texto. Qual descrição está correta?",
  certa: ["Daniel terceirizou a leitura; Ana fez leitura mediada, na etapa de auditar o registro do protocolo Manual antes de IA.", "Mediada: você lê, registra o que entendeu e só depois usa a ferramenta. Terceirizada: a síntese ocupa o lugar da sua leitura."],
  erradas: [
    ["Os dois fizeram leitura mediada, pois ambos usaram a ferramenta para entender melhor o artigo.", "O que distingue é a ordem e quem leu primeiro."],
    ["Daniel fez leitura mediada, mais eficiente por usar o artigo inteiro, e Ana terceirizou ao entregar seu registro à ferramenta para auditoria.", "Ana leu e registrou ANTES; a ferramenta só audita o registro dela."],
    ["Ana terceirizou a leitura porque entregou à ferramenta só o registro, sem o artigo.", "Entregar só o registro é o método: a ferramenta não substitui a leitura."],
    ["Nenhum dos dois: leitura mediada exige que a ferramenta leia o artigo inteiro e depois resuma.", "É o oposto: mediada exige leitura humana primeiro."]
  ] },
{ q: 5, tema: "Julgar uma síntese",
  e: "Uma síntese diz: “o estudo prova que aulas gravadas reduzem a evasão em todos os cursos”. O artigo analisou um único curso técnico, em uma cidade, por um semestre, e diz apenas que os dados “indicam uma associação”. Qual leitura é adequada?",
  certa: ["É conclusão esticada, mais ampla que o estudo permite; falha de raciocínio, e é preciso conferir quem foi estudado, onde e quando.", "Verificação de raciocínio: a conclusão se sustenta? Pedir “sem imprecisões” quase dobra a chance de esticar (Peters e Chin-Yee, 2025)."],
  erradas: [
    ["É falha de adequação: a síntese não responde à pergunta que o leitor fez à ferramenta.", "A síntese até responde; o problema é a amplitude da conclusão."],
    ["É falha factual provável: os números estão errados e não há como conferi-los no artigo.", "O problema é o alcance da conclusão, não os números."],
    ["Não há problema: basta pedir à mesma ferramenta que refaça a síntese “sem imprecisões”.", "Esse pedido quase dobrou a chance de conclusão esticada."],
    ["É referência fabricada: o artigo citado provavelmente não existe no periódico indicado.", "Nada no enunciado sugere obra inexistente."]
  ] },
{ q: 5, tema: "Ordem da conferência",
  e: "Rafael tem poucos minutos e uma síntese com seis afirmações. Consegue abrir a fonte hoje de apenas duas. Uma delas é o número que sustenta a recomendação central do relatório dele; outra é a data de publicação do estudo, sem impacto no argumento. Como decidir por onde começar?",
  certa: ["Conferir primeiro o que tem maior consequência se estiver errado e cuja fonte ele consegue abrir hoje: o número da recomendação central.", "Com pouco tempo: verificabilidade inclui conseguir abrir a fonte hoje; raridade dá lugar à consequência se estiver errada."],
  erradas: [
    ["Conferir as mais raras, mesmo sem acesso à fonte hoje, porque raridade é o único critério da fila e a consequência do erro não deve entrar na conta.", "Sem acesso à fonte hoje, a conferência não acontece; a raridade cede lugar à consequência."],
    ["Pedir à mesma ferramenta que confirme as seis e só conferir à mão se ela divergir.", "Repetir o pedido à mesma ferramenta não substitui a conferência na fonte."],
    ["Conferir as mais fáceis de achar, qualquer que seja o peso delas no argumento do relatório.", "Facilidade sem considerar consequência deixa o risco maior sem conferência."],
    ["Conferir seguindo a ordem em que aparecem, para que nenhuma fique para trás.", "Ordem de aparição não é critério de risco."]
  ] },

/* ============================== Q6 ============================== */
{ q: 6, tema: "Medida indireta (proxy)",
  e: "Um sistema hospitalar foi treinado para prever o gasto com saúde de cada paciente, e esse valor decide quem recebe acompanhamento extra. Pacientes de um grupo precisam estar mais doentes do que os de outro para atingir a mesma pontuação. O que explica o resultado?",
  certa: ["O gasto é uma medida indireta da necessidade de cuidado e captura também desigualdade de acesso, não só doença.", "Proxy: o sistema mede o que está disponível no lugar do que interessa (Obermeyer et al., 2019)."],
  erradas: [
    ["Falha de implementação: o algoritmo calculou errado os gastos e basta corrigir o código.", "A medida escolhida é que está torta; o código pode estar certo."],
    ["Má intenção de quem projetou o sistema, que quis prejudicar um grupo específico.", "O dano ocorre sem que ninguém o queira e continua tendo responsáveis."],
    ["Tensão ética: acompanhamento e economia são valores legítimos que não cabem juntos na decisão.", "Não é uma disputa entre dois valores; é uma medida inadequada."],
    ["Faltam mais dados do mesmo tipo: com mais registros de gasto, o viés desaparece.", "Mais dados de gasto repetem o mesmo proxy."]
  ] },
{ q: 6, tema: "Bússola de Decisão Ética",
  e: "Uma plataforma de recrutamento ordena candidatos com IA. Quem fica mal ranqueado não sabe que existe um ranking automatizado, nem a quem reclamar ou quem poderia mudar a decisão. Quais perguntas da Bússola esse caso mais evidencia?",
  certa: ["Sabe e Responde: as pessoas afetadas não sabem da decisão automatizada nem têm para onde reclamar.", "SABE: sabem que há algoritmo, que critérios pedir e a quem? RESPONDE: ter para onde reclamar + alguém com poder de mudar."],
  erradas: [
    ["Quem e Custa: os candidatos são os usuários do sistema e quem paga a conta de manter o ranking em operação é a plataforma.", "Candidatos são AFETADOS, não usuários. O caso descreve ignorância sobre a decisão e falta de recurso."],
    ["Custa e Sabe: o ponto central é a energia consumida pelo ranking e quem a paga.", "Nada no enunciado fala de custo de operação."],
    ["Apenas Quem: separar usuário de afetado já resolve tudo o que o caso apresenta.", "Quem é importante, mas o caso traz ausência de transparência e de recurso."],
    ["Responde e Custa: o foco é saber quem paga pelos erros do sistema.", "“Responde” é sobre quem responde ao erro, não sobre quem paga a infraestrutura."]
  ] },
{ q: 6, tema: "Declaração de uso",
  e: "Ao final de um trabalho, o estudante escreve: “Utilizei IA generativa na elaboração deste trabalho e revisei tudo”. Qual a avaliação dessa declaração?",
  certa: ["Está incompleta: falta nomear a ferramenta e para quê, e dizer o que foi conferido, em que parte e como.", "Duas metades: (1) qual ferramenta e para quê; (2) o que você conferiu, onde e como. “Revisei tudo” não cumpre a segunda."],
  erradas: [
    ["Está completa: informa o uso da ferramenta e a revisão do texto, o que é tudo o que a regra de declaração exige de quem assina.", "Não nomeia a ferramenta nem diz como e o que foi conferido."],
    ["Falta apenas citar a ferramenta como coautora, já que ela participou da redação.", "A ferramenta não pode ser autora porque não responde pelo trabalho."],
    ["É dispensável: só se declara quando o texto inteiro é gerado pela ferramenta.", "A declaração vale para qualquer participação de IA no trabalho."],
    ["Está completa se o professor aceitar, pois a forma da declaração é livre.", "A regra pede duas metades específicas."]
  ] },
{ q: 6, tema: "Tensão ética",
  e: "Uma coordenação precisa dividir uma verba fixa entre bolsas de permanência e um laboratório de acessibilidade. Os dois fins são legítimos; reforçar um reduz o outro. Como classificar o problema e o que fazer?",
  certa: ["É uma tensão ética: nomear os dois lados, dizer qual cedeu e o que faria a coordenação mudar de ideia.", "Tensão = dois valores legítimos que não cabem inteiros na mesma decisão (a água da jarra que não enche os dois copos)."],
  erradas: [
    ["É uma falha de implementação: achar quem montou mal o sistema, ajustar o que ele fez e a divisão da verba estará resolvida.", "Falha de implementação vem de uma escolha de quem montou; aqui há dois valores disputando verba."],
    ["É um problema estrutural: corrigir os dados de treino e o conflito desaparece.", "Problema estrutural vem dos dados; não há treino aqui."],
    ["É dano sem má intenção: como ninguém quer prejudicar ninguém, não há decisão a tomar.", "Há decisão e há responsáveis."],
    ["É questão de piso: cumprir o mínimo legal e a decisão estará resolvida e justificada.", "Piso é um mínimo; a divisão da verba ainda exige deliberação com razões apresentadas."]
  ] },
{ q: 6, tema: "Recomendação forte",
  e: "Duas recomendações sobre a verba. A: “Sem dúvida o certo é priorizar bolsas; qualquer outra escolha é irresponsável.” B: “Priorizo as bolsas; o laboratório cede parte do prazo; mudaria de ideia se o número de estudantes com deficiência dobrasse.” Qual é a recomendação forte?",
  certa: ["B, porque nomeia o que cedeu e o que a faria mudar de ideia; a força está na justificativa que outra pessoa pode acompanhar.", "Recomendação forte: 3 passos (nomear os dois lados, dizer qual cedeu, o que faria mudar). A firmeza do tom não entra na conta."],
  erradas: [
    ["A, porque a ausência de dúvida demonstra convicção e dá segurança a quem decide, além de mostrar que a escolha foi bem pensada e que o outro lado não tem razões.", "A firmeza do tom não entra na conta."],
    ["A, porque declarar irresponsável a outra opção encerra o debate de maneira definitiva.", "Sem razões acompanháveis, não há deliberação."],
    ["Nenhuma, porque toda recomendação sobre tensão ética é igualmente subjetiva.", "Há diferença de qualidade: justificativas conferíveis × tom firme."],
    ["B, mas só seria forte se a coordenação inteira concordasse com ela por unanimidade.", "A força vem da justificativa, não do consenso."]
  ] },

/* ============================== Q7 ============================== */
{ q: 7, tema: "Sinais do padrão",
  e: "Colegas afirmam que um texto “foi feito por IA” porque repete uma palavra de estilo, traz elogios vagos e usa listas de três abstrações. A autora garante que escreveu sozinha. Qual leitura está de acordo com a quinzena?",
  certa: ["Os sinais descrevem o texto, mas não dizem quem escreveu; uma pessoa também escreve com o padrão, por hábito ou por pressa.", "O sinal mostra o padrão. Para saber quem escreveu, é preciso outra informação."],
  erradas: [
    ["Os três sinais juntos comprovam que o texto foi gerado por IA e a autora mentiu.", "Os sinais não provam autoria."],
    ["Basta um programa detector: se ele marcar como texto de máquina, a autoria está provada.", "Detectores medem previsibilidade e erram, sobretudo com quem escreve em segunda língua."],
    ["Pessoas nunca produzem esses sinais, que são exclusivos de textos de ferramentas.", "Pessoas também escrevem com o padrão."],
    ["Os sinais só valem em inglês, então não podem ser usados para analisar textos em português.", "Os sinais (elogio vazio, lista de três itens) existem em qualquer língua."]
  ] },
{ q: 7, tema: "Detectores",
  e: "Um professor passa as redações da turma por um programa detector, que marca como “texto de máquina” seis de dez redações de estudantes que escrevem em inglês como segunda língua. Qual cautela é adequada?",
  certa: ["Detectores medem a previsibilidade das palavras e marcam bem mais quem escreve em segunda língua; o resultado não prova autoria.", "Liang et al. (2023): mais de 61% das redações de quem escreve em inglês como segunda língua × cerca de 5% de nativos."],
  erradas: [
    ["O resultado confirma que a maioria dos estudantes terceirizou a escrita para a ferramenta.", "Taxa alta em segunda língua é viés do detector."],
    ["O detector é confiável, pois seu índice de acerto é igual para qualquer grupo de escritores.", "O estudo mostra desigualdade no erro entre grupos."],
    ["O detector é confiável apenas quando indica texto humano, e nunca quando indica texto de máquina, pois sua taxa de erro é igual para todos.", "Não há essa assimetria na quinzena."],
    ["Basta pedir à ferramenta de IA que diga se ela mesma escreveu cada redação.", "A ferramenta não tem como atestar autoria."]
  ] },
{ q: 7, tema: "Ideia emprestada × defendida",
  e: "Um estudante incluiu no trabalho a frase sugerida pela ferramenta: “a gamificação aumenta o engajamento”. Na defesa, perguntam por quê. Ele responde: “porque os alunos ficam mais engajados quando há jogos”. Qual a avaliação?",
  certa: ["Ideia emprestada: ele repete a frase com outras palavras e não traz razão externa a ela, como dado, fonte ou mecanismo.", "Defendida = explicada com razão fora da frase e mantida diante de quem discorda."],
  erradas: [
    ["Ideia defendida, pois repetir com palavras próprias a mesma afirmação demonstra que ele compreendeu o assunto e pode sustentá-lo.", "Parafrasear a mesma ideia não é razão nova (ilusão de profundidade explicativa)."],
    ["Ideia defendida, pois a afirmação é plausível e amplamente aceita entre os colegas.", "Plausível e aceita não é o critério; a razão precisa estar fora da frase."],
    ["Inválida, pois uma ideia sugerida pela ferramenta nunca pode entrar num trabalho acadêmico.", "Aceitar uma ideia da ferramenta é uso legítimo."],
    ["Emprestada somente por ter vindo da IA, mesmo que ele apresentasse dado e fonte.", "Emprestada/defendida depende de haver ou não razão, não da origem."]
  ] },
{ q: 7, tema: "Revisado × conferido",
  e: "A ferramenta revisou o relatório de Beatriz. Sem erros de língua, mas a frase “os dados indicam que desligar os monitores pode reduzir o consumo” virou “os dados comprovam que desligar os monitores reduz o consumo”. A medição durou um mês numa só biblioteca. O que Beatriz deve fazer?",
  certa: ["Devolver a frase original: a revisão mudou o grau de certeza, e um mês de medição sustenta “indicam” e “pode reduzir”.", "Revisado ≠ conferido. Terceira pergunta da conferência: qual frase mudou de sentido?"],
  erradas: [
    ["Aceitar, pois a correção deixou a conclusão mais clara e mais forte, e o texto continua sem nenhum erro de língua após a revisão.", "Texto sem erro de língua pode afirmar mais do que os dados sustentam."],
    ["Aceitar e registrar como Aceito, já que a ferramenta tem mais conhecimento que ela.", "Registrar não corrige o grau de certeza trocado."],
    ["Pedir à própria ferramenta que reveja a revisão, sem apontar critério ou onde olhar.", "Auto-revisão sem critério de fora pode piorar o resultado."],
    ["Aceitar, pois “comprovam” e “indicam” são sinônimos e a diferença é só de estilo.", "Sugerir × provar mudam o que o texto afirma."]
  ] },
{ q: 7, tema: "Registro por parágrafo",
  e: "Mariana pediu uma abertura à ferramenta e recebeu elogio vazio com lista de três abstratos: não usou nenhum trecho. No segundo parágrafo, a ferramenta reescreveu o texto e ela mudou três frases. O terceiro parágrafo foi escrito sem a ferramenta. Quais registros por parágrafo correspondem?",
  certa: ["Recusado, Modificado e Meu, cada um com seu motivo e o pedido feito à ferramenta, com a data.", "Recusado = ela sugeriu e você tirou. Modificado = ela escreveu/revisou e você mudou. Meu = a ferramenta não entrou."],
  erradas: [
    ["Aceito, Aceito e Meu, pois a ferramenta participou dos dois primeiros parágrafos.", "Aceito é quando ficou como veio; aqui ela recusou e modificou."],
    ["Recusado, Aceito e Meu, pois as três frases mudadas por ela ainda são essencialmente da ferramenta e nada foi modificado.", "Se ela mudou o texto, é Modificado."],
    ["Modificado, Modificado e Meu, pois nos dois primeiros a ferramenta escreveu algo.", "No primeiro, nada foi aproveitado: Recusado."],
    ["Recusado, Modificado e Aceito, pois o terceiro parágrafo foi o que mais lhe agradou.", "Sem ferramenta, o parágrafo é Meu."]
  ] }
];

/* ===== Formato "afirmações I–IV" (uma por quinzena), escritas a partir do e-book oficial ===== */
QUESTOES.push(
{ q: 1, tema: "Afirmações I–IV: tipos de custo e naturalização",
  e: "Um aplicativo de música monta todos os dias uma lista personalizada, a partir das faixas que cada pessoa ouviu, pulou ou repetiu. A lista chega pronta, sem custo aparente, e muitas pessoas passam a ouvir apenas o que ela sugere.\nAvalie as afirmações:\nI. O aplicativo funciona como um agente racional, orientado por um objetivo escolhido pela empresa.\nII. Ouvir só o que a lista sugere, sem perguntar com que critério ela foi montada, é um exemplo de naturalização.\nIII. Como a lista chega sem custo aparente, a ilusão da gratuidade se confirma: gerar a lista não consome energia nem água.\nIV. Cada lista gerada é uma inferência: consome pouco por uso, mas o consumo se repete milhões de vezes por dia.\nÉ correto o que se afirma em:",
  certa: ["I, II e IV, apenas.", "I (agente racional com objetivo da empresa), II (naturalização) e IV (inferência repetida) estão certas. A III é a ilusão da gratuidade desfeita: há consumo de energia e água."],
  erradas: [
    ["I e II, apenas.", "Está incompleta: a IV também é verdadeira (cada lista é uma inferência, pequena por uso mas repetida milhões de vezes)."],
    ["II e III, apenas.", "A III é falsa (gratuidade é uma ilusão) e a I e a IV, verdadeiras, ficaram de fora."],
    ["I, III e IV, apenas.", "Inclui a III, falsa, e deixa de fora a II, que é verdadeira."],
    ["III e IV, apenas.", "A III é falsa; a I e a II, verdadeiras, ficaram de fora."]
  ] },
{ q: 2, tema: "Afirmações I–IV: geração, tom e alucinação",
  e: "Uma estudante de Engenharia pergunta, a um assistente de IA sem acesso à internet, qual é o prazo de trancamento da sua faculdade. A resposta vem bem escrita e confiante.\nAvalie as afirmações:\nI. O modelo calculou a continuação mais provável do texto; em nenhuma etapa da geração ele confere se a frase é verdadeira.\nII. Como a resposta é coerente e bem escrita, é certo que o modelo consultou uma fonte sobre o prazo.\nIII. O tom cordial do assistente vem do pré-treino, que já ensina o modelo a seguir instruções.\nIV. Se o texto contradissesse um documento que ela tivesse anexado, seria uma alucinação intrínseca.\nÉ correto o que se afirma em:",
  certa: ["I e IV, apenas.", "I: nenhuma etapa confere a verdade. IV: contradizer o material fornecido é alucinação intrínseca. II é falsa (o modelo estima, não consulta) e III é falsa (o tom vem de ajustes como o RLHF)."],
  erradas: [
    ["II e III, apenas.", "Ambas são falsas: o modelo não consulta fonte, e o pré-treino sozinho não ensina a seguir instruções."],
    ["I, II e IV, apenas.", "Inclui a II, falsa: coerência não prova consulta a fonte."],
    ["I e III, apenas.", "A III é falsa (o tom vem do RLHF) e a IV, verdadeira, ficou de fora."],
    ["II e IV, apenas.", "A II é falsa e a I, verdadeira, ficou de fora."]
  ] },
{ q: 3, tema: "Afirmações I–IV: Centauro, conferência e responsabilidade",
  e: "Joana, técnica de segurança do trabalho, usa uma ferramenta de IA para resumir as reuniões semanais. Ela define antes o que pede à ferramenta e o que continua sendo dela, revisa o resumo, porque participou da reunião, e assina. A decisão de interditar uma área é só dela. Aprendeu também a escrever instruções para a ferramenta montar o resumo no formato da empresa.\nAvalie as afirmações:\nI. Definir antes o que delega e o que mantém é característica do modo Centauro, e o trabalho já nasce auditável.\nII. Se o resumo vier em tom seguro, Joana pode dispensar a conferência, porque o tom indica que a ferramenta acertou.\nIII. Mesmo que a ferramenta tenha executado a tarefa, quem entrega e assina responde pelo resultado.\nIV. Escrever as instruções para a ferramenta é uma competência emergente, pois existe porque a IA existe.\nÉ correto o que se afirma em:",
  certa: ["I, III e IV, apenas.", "I (Centauro: divisão antes, auditável), III (quem entrega responde) e IV (competência emergente) estão certas. II é falsa: o tom não indica acerto."],
  erradas: [
    ["I e III, apenas.", "Está incompleta: a IV também é verdadeira."],
    ["II e III, apenas.", "A II é falsa (tom confiante não indica acerto) e a I e a IV ficaram de fora."],
    ["I, II e IV, apenas.", "Inclui a II, falsa, e deixa de fora a III, verdadeira."],
    ["I, II, III e IV.", "A II é falsa: o modelo é treinado de modo que chutar pontua e “não sei” vale zero, então o tom não mostra se está certo."]
  ] },
{ q: 4, tema: "Afirmações I–IV: janela, componentes e iteração",
  e: "Rita pede à ferramenta: “Faça um comunicado sobre a escala de feriados de dezembro”. A escala real está numa planilha que ela não colou. Ela quer reescrever o pedido com mais cuidado.\nAvalie as afirmações:\nI. Uma conversa nova herda o histórico da conversa anterior, desde que seja a mesma pessoa.\nII. Objetivo e Restrições pesam mais no resultado, porque geram critério para conferir o que voltou.\nIII. “No máximo cinco linhas” é uma instrução verificável; “seja breve” não é.\nIV. Se a ferramenta revisar a própria resposta sem nenhum critério de fora, o acerto tende a subir.\nÉ correto o que se afirma em:",
  certa: ["II e III, apenas.", "II: Objetivo e Restrições geram critério de conferência. III: limite numérico é verificável, “breve” depende de opinião. I é falsa (conversa nova começa sem histórico) e IV é falsa (sem critério de fora o acerto pode cair)."],
  erradas: [
    ["I e II, apenas.", "A I é falsa: uma conversa nova começa sem o histórico da anterior."],
    ["I, II e III, apenas.", "Inclui a I, falsa."],
    ["II, III e IV, apenas.", "Inclui a IV, falsa: a auto-revisão sem critério externo pode piorar o resultado (95,5% para 89,0% no estudo do e-book)."],
    ["III e IV, apenas.", "A IV é falsa e a II, verdadeira, ficou de fora."]
  ] },
{ q: 5, tema: "Afirmações I–IV: citações, leitura e síntese",
  e: "Uma orientanda usa um assistente de IA para ajudar em um trabalho. Ela recebe uma síntese e uma lista de referências, e precisa decidir como conferir tudo antes de entregar.\nAvalie as afirmações:\nI. Conferir apenas o título da referência é suficiente para revelar os quatro erros de citação.\nII. Uma referência que existe, com autor, ano e periódico corretos, ainda pode estar errada no trabalho, por exemplo se o texto não diz o que a citação afirma.\nIII. Na leitura terceirizada, a pessoa lê e registra o que entendeu antes de usar a ferramenta.\nIV. Uma síntese correta que não responde à pergunta feita não passa na verificação de adequação.\nÉ correto o que se afirma em:",
  certa: ["II e IV, apenas.", "II: só abrindo o texto citado aparecem erro substantivo, generalização e inversão. IV: é a falha de adequação. I é falsa (o título só revela a referência fabricada) e III descreve a leitura mediada, não a terceirizada."],
  erradas: [
    ["I e II, apenas.", "A I é falsa: conferir só o título revela apenas a referência fabricada."],
    ["II e III, apenas.", "A III é falsa: ler e registrar antes é a leitura mediada; na terceirizada a síntese ocupa o lugar da leitura."],
    ["I, II e IV, apenas.", "Inclui a I, falsa."],
    ["III e IV, apenas.", "A III é falsa e a II, verdadeira, ficou de fora."]
  ] },
{ q: 6, tema: "Afirmações I–IV: Bússola, proxy, declaração e tensão",
  e: "Uma coordenação usa um sistema de IA que prevê as horas de acesso de cada estudante ao ambiente virtual e dá prioridade a vagas de tutoria a quem tem menos horas. Um grupo de estudantes questiona o critério.\nAvalie as afirmações:\nI. A Bússola de Decisão Ética entrega um veredito: diz se o sistema é justo ou injusto.\nII. Horas de acesso são uma medida indireta que representa perfeitamente a necessidade de apoio, por isso não deixam ninguém de fora.\nIII. Se a coordenação usar a ferramenta para redigir o edital, a declaração de uso deve dizer qual ferramenta foi usada e para quê, e também o que foi conferido, em que parte e como.\nIV. Se a análise já aponta um culpado e uma solução simples, ela já chegou à tensão ética.\nÉ correto o que se afirma em:",
  certa: ["III, apenas.", "III descreve as duas metades da declaração de uso. I é falsa (a Bússola não dá veredito, organiza o que olhar), II é falsa (a medida indireta deixa gente de fora) e IV é falsa (culpado e solução simples indicam que ainda não chegou à tensão)."],
  erradas: [
    ["I e III, apenas.", "A I é falsa: a Bússola não dá veredito."],
    ["II e III, apenas.", "A II é falsa: horas conectadas medem também acesso e modo de estudar, e deixam gente de fora."],
    ["III e IV, apenas.", "A IV é falsa: se já há culpado e solução simples, a análise ainda não chegou à tensão."],
    ["I, II, III e IV.", "Só a III é verdadeira."]
  ] },
{ q: 7, tema: "Afirmações I–IV: padrão, detectores, revisão e registro",
  e: "Beatriz pediu à ferramenta que revisasse o relatório. Um colega diz que a abertura “parece de IA” porque traz elogio vazio e uma lista de três abstrações. Outro defende rodar um programa detector. Beatriz escreveu tudo sozinha, exceto uma frase revisada pela ferramenta.\nAvalie as afirmações:\nI. Os sinais do padrão descrevem o texto, mas não dizem quem o escreveu: uma pessoa também escreve com o padrão.\nII. Programas detectores marcaram como texto de máquina bem mais redações de quem escreve inglês como segunda língua do que de falantes nativos.\nIII. “Revisado” e “conferido” significam a mesma coisa: se a ferramenta revisou, o texto está conferido.\nIV. A declaração de uso e o registro por parágrafo respondem à mesma pergunta, por isso um dispensa o outro.\nÉ correto o que se afirma em:",
  certa: ["I e II, apenas.", "I: o sinal não diz quem escreveu. II: mais de 61% contra cerca de 5% (Liang et al., 2023). III é falsa (conferido é você ler do começo ao fim) e IV é falsa (a declaração vale para o trabalho todo; o registro responde “em qual parágrafo”)."],
  erradas: [
    ["I, II e III, apenas.", "Inclui a III, falsa: revisado é alguém ter feito correções; conferido é você ter lido tudo para ver se ainda diz o que queria."],
    ["II e IV, apenas.", "A IV é falsa e a I, verdadeira, ficou de fora."],
    ["I e III, apenas.", "A III é falsa e a II, verdadeira, ficou de fora."],
    ["III e IV, apenas.", "As duas são falsas."]
  ] }
);
