---
name: login_sessao_navegador
description: Dá a uma automação acesso autorizado a um site com login usando uma sessão que o próprio dono da conta abriu em um perfil separado do navegador. Use quando o login por formulário for barrado por verificação humana, código por e-mail ou login único, ou quando não for desejável guardar a senha.
---

# Propósito

Permitir que uma ferramenta leia páginas às quais o usuário já tem acesso, sem automatizar o login. A pessoa entra manualmente em um navegador comum; a automação reaproveita a sessão salva.

Esta skill é independente: para usar em outro projeto, copie a pasta `login_sessao_navegador/` inteira.

# Por que esta estratégia

| Abordagem | Quando usar | Limitação |
|---|---|---|
| Usuário e senha em `.env` + requisições HTTP | Login por formulário simples, sem verificação humana | Exige guardar a senha |
| Navegador automatizado preenchendo o login | Raramente | Costuma ser barrado pela verificação humana |
| **Sessão aberta pela pessoa em perfil separado** | Verificação humana, código por e-mail ou login único | Exige novo login manual quando a sessão expira |

Caso de origem (dezembro de 2026, plataforma construída no Circle): o navegador automatizado parou na etapa do e-mail, com o Turnstile (verificação humana da Cloudflare) em execução. Com o login feito pela pessoa, a página do curso abriu normalmente. Uma configuração da página indicava o Turnstile como desativado; só o tráfego de rede mostrou que ele estava ativo.

# Pré-requisitos

- O usuário é dono da conta e autorizou o uso. Verifique os termos do site sobre acesso automatizado e informe se não foram lidos.
- `uv` e Microsoft Edge instalados. O fluxo foi testado somente no Windows.

# Workflow

Execute os comandos a partir da pasta desta skill.

1. **Reconhecer o login, sem enviar dados.** Descubra se é formulário simples, login único ou se há verificação humana. Se for formulário simples, prefira `.env`.
2. **Combinar com o usuário.** Explique que ele fará o login em uma janela separada e que a sessão ficará salva na máquina.
3. **Abrir a janela:**
   ```bash
   uv run scripts/sessao_navegador.py abrir --projeto nome-do-projeto --url https://site/login
   ```
4. **Aguardar o login.** O usuário entra na conta, recusa a sincronização do navegador e **fecha a janela**. O perfil não pode ser usado por dois processos ao mesmo tempo.
5. **Testar a sessão** com um texto que só aparece para quem está logado:
   ```bash
   uv run scripts/sessao_navegador.py testar --projeto nome-do-projeto --url https://site/area-logada --texto "Minha conta"
   ```
6. **Ler o mínimo primeiro.** Comece por títulos ou índice, mostre ao usuário e só então avance.
7. **Usar na ferramenta do projeto** com o mesmo perfil:
   ```python
   contexto = playwright.chromium.launch_persistent_context(
       str(pasta_perfil), channel="msedge", headless=True
   )
   ```

A leitura roda sem janela, para não atrapalhar o usuário; só o login precisa dela. Em `testar`, `--janela` mostra o navegador. Se o site recusar o modo sem janela, pare e avise o usuário.

## Códigos de saída de `testar`

| Código | Significado | O que fazer |
|:-:|---|---|
| 0 | Sessão válida | Prosseguir |
| 3 | Texto esperado ausente | Conferir o texto; se a sessão expirou, repetir a partir do passo 3 |
| 4 | O site pediu verificação humana | Parar e avisar o usuário |
| 5 | Perfil inexistente ou em uso | Rodar `abrir` ou fechar a janela |
| 6 | Falha ao abrir a página | Conferir endereço e rede |

# Onde fica a sessão

No Windows, em `%LOCALAPPDATA%\<projeto>\perfil-navegador`. O script recusa caminhos dentro de um repositório Git.

**Para revogar:** saia da conta pela janela do perfil, ou encerre as sessões nas configurações do site, e depois apague a pasta.

# Restrições

- **NUNCA** contorne a verificação humana: sem disfarçar a automação, sem serviços de resolução de captcha e sem insistir após uma recusa.
- **NUNCA** use o perfil pessoal do usuário nem copie cookies dele: ali estão também e-mail, trabalho e outras contas.
- **NUNCA** versione, envie ou exiba o perfil, cookies, senha ou e-mail. A pasta do perfil equivale a uma credencial.
- **NUNCA** peça a senha no chat.
- **SEMPRE** leia em ritmo lento, uma página por vez, e só o que o usuário pediu.
- **SEMPRE** pare quando o site recusar o acesso. O plano alternativo é o usuário salvar a página (`Ctrl+S`) e a ferramenta converter o arquivo local.
