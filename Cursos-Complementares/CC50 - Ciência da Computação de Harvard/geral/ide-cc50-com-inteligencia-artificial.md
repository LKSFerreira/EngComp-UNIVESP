# Nossos Canais

> Texto da Fundação Estudar, extraído da plataforma do CC50.
> Arquivo gerado por `tools/extrair_cc50.py`; anote no caderno, não aqui.

<!-- topico:733412 -->
## IDE CC50 com Inteligência Artificial

[Abrir na plataforma](https://ead.estudar.org.br/c/cc50-o-curso-de-ciencia-da-computacao-de-harvard-no-brasil/sections/196910/lessons/733412)

### Como acessar?

O [Visual Studio Code para o CC50](<https://cs50.dev/>) é um “ambiente de desenvolvimento integrado” baseado na web que permite programar “na nuvem”, sem instalar nenhum software localmente. Na verdade, o VS Code para o CC50 fornece seu próprio “espaço de trabalho” - ou seja, espaço de armazenamento (codespace) - no qual você pode salvar seus próprios arquivos e pastas.

### Não tenho uma conta no [GitHub](<https://github.com/>), como posso criar uma conta?

Siga o passo a passo no tutorial abaixo.

▶️ [CC50: Como criar sua Conta no GitHub?](<https://www.youtube.com/watch?v=UHARV0Y3r3A>)

### Login

Vá para [Visual Studio Code para o CC50](<https://cs50.dev/>) e clique em “Log In” para acessar seu IDE CS50.

Depois que seu IDE carregar, você verá que (por padrão) ele está dividido em três partes. No topo do CS50 IDE está o seu “editor de texto”, onde você escreverá todos os seus programas. Na parte inferior é uma “janela de terminal”, uma interface de linha de comando (CLI) que permite explorar os arquivos e diretórios do seu espaço de trabalho, compilar código e executar programas. À esquerda está o seu “navegador de arquivos”, que mostra todos os arquivos e pastas atualmente em seu IDE.

Acompanhe o vídeo a seguir. No tutorial abaixo, o usuário já está logado com sua conta do GitHub.

▶️ [Plataforma cs50.dev com Inteligência Artificial](<https://youtu.be/qTknCSCC16A>)

Comece clicando dentro da janela do seu terminal. Você deve descobrir que seu “prompt” se parece com o abaixo.

```
$
```

Clique dentro da janela do terminal e digite:

```
mkdir primeiro_programa
```

Seguido de **Enter** para criar um diretório chamado primeiro_programa dentro do seu diretório pessoal. Tome cuidado para não negligenciar espaços ou qualquer outro caractere nos comandos apresentados!

Daqui em diante, executar um comando significa **digitá-lo em uma janela de terminal e, em seguida, pressionar Enter**. Os comandos são “sensíveis a maiúsculas e minúsculas”, portanto, certifique-se de não digitar em maiúsculas quando se refere a minúsculas ou vice-versa.

Agora execute

```
cd primeiro_programa
```

para entrar (ou seja, abrir) esse diretório. Seu prompt agora deve se parecer com o abaixo.

```
primeiro_programa/ $
```

Do contrário, refaça seus passos e veja se consegue determinar onde errou.

Agora execute

```
mkdir olamundo
```

para criar um novo diretório chamado **olamundo** dentro do seu diretório **primeiro_programa**. Então execute:

```
cd olamundo
```

para mover-se para esse diretório.

#### Vamos escrever seu primeiro programa?

No menu File, clique em New File e salve-o (como por meio da opção Save no menu File) como olamundo.c dentro do diretório /primeiro_programa /olamundo.

Escreva seu primeiro programa, digitando precisamente estas linhas no arquivo criado:

```
#include <stdio.h>

int main(void)
{
    printf("hello, world!\n");
}
```

Observe como o CS50 IDE adiciona “realce de sintaxe” (ou seja, cor) conforme você digita, embora a escolha de cores do CS50 IDE possa ser diferente da escolha deste conjunto de problemas. Essas cores não são realmente salvas dentro do próprio arquivo, eles são apenas adicionados pelo CS50 IDE para destacar a sintaxe. Se você não tivesse salvado o arquivo como **olamundo.c** desde o início, o CS50 IDE não saberia (pela falta da extensão do nome do arquivo) que você está escrevendo o código C, caso em que essas cores estariam ausentes.

### Listagem de arquivos

A seguir, na janela do seu terminal, imediatamente à direita do prompt (~/primeiro_programa /olamundo $), execute

```
ls
```

Você deve ver apenas **olamundo.c**.

Isso porque você acabou de listar os arquivos em sua pasta olamundo. Em particular, você executou um comando chamado ls, que é uma abreviação de "list". É um comando usado com tanta frequência que seus autores o chamaram apenas de ls para salvar as teclas digitadas. Faz sentido?

### Compilando programas

Agora, antes de podermos executar o programa **olamundo.c**, lembre-se de que devemos compilá-lo com um compilador, traduzindo-o do código-fonte para o código de máquina (ou seja, zeros e uns). Execute o comando abaixo para fazer exatamente isso:

Abra o terminal novamente, se ainda não estiver aberto, e verifique se você está no diretório **~/primeiro_programa/olamundo.**

Se estiver, execute:

```
make olamundo
```

E então execute este novamente:

```
ls
```

Desta vez, você deve ver não apenas **olamundo.c**, mas também **olamundo**. Agora você traduziu o código-fonte em **olamundo**.c em código de máquina em **olamundo**.

Agora execute o próprio programa executando o seguinte.

```
./olamundo
```

hello, world!

### Obtendo o input do usuário

Basta dizer, não importa como você compila ou executa este programa, ele sempre imprime *hello, world*. Vamos personalizá-lo um pouco, assim como fizemos em sala de aula.

Modifique este programa de forma que ele primeiro solicite o nome do usuário e, em seguida, imprima “*hello, usuário”* onde usuário é o nome real do quem esta executando o programa.

Como antes, certifique-se de compilar seu programa com:

```
make olamundo
```

E certifique-se de executar seu programa, testando-o algumas vezes com entradas diferentes, com:

```
./olamundo
```
<!-- /topico:733412 -->
