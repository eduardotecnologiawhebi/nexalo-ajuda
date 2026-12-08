---
titulo: "Como configurar um domínio de envio de e-mail com SPF, DKIM e DMARC"
categoria: email
descricao: "Autentique o domínio da sua subconta no DNS com SPF, DKIM e DMARC para melhorar a entregabilidade."
atualizado: 2026-12-08
---

Para que seus e-mails cheguem à caixa de entrada e não ao spam, o domínio de envio precisa ser autenticado com **SPF**, **DKIM** e **DMARC**. Gmail e Yahoo bloqueiam ou mandam para o spam e-mails em massa sem essa autenticação.

* **SPF:** informa quais serviços podem enviar e-mails em nome do seu domínio.
* **DKIM:** assina cada e-mail, comprovando que ele não foi alterado.
* **DMARC:** define o que os provedores devem fazer com e-mails que falharem nessas verificações.

## Use um subdomínio de envio

Em vez do domínio principal, use um subdomínio dedicado, como **mg.suaempresa.com.br** ou **mail.suaempresa.com.br**. Isso protege a reputação do e-mail do dia a dia da empresa.

## Passo 1: adicione o domínio na plataforma

1. Na sua subconta, abra as configurações de **E-mail** (serviços de e-mail) e escolha adicionar um **domínio dedicado de envio**.
2. Informe o subdomínio escolhido.
3. A plataforma mostra a tabela exata dos registros DNS. Use sempre os valores exibidos por ela, pois as chaves são exclusivas da sua conta.

## Passo 2: publique os registros no DNS

Acesse o painel onde o DNS do domínio é gerenciado (Registro.br, Cloudflare, GoDaddy ou similar) e crie os registros indicados. Em geral são:

* **TXT** do subdomínio, com o **SPF**.
* **TXT** de **DKIM**, com a chave fornecida pela plataforma.
* **CNAME** de rastreamento (exemplo: nome **email.mg**).
* **MX** do subdomínio, se a plataforma pedir.

No Cloudflare, deixe esses registros como **somente DNS** (nuvem cinza), nunca com proxy.

## Passo 3: crie o registro DMARC

No DNS do domínio, crie um registro **TXT** com o nome **_dmarc** e valor inicial de monitoramento, por exemplo:

**v=DMARC1; p=none; rua=mailto:dmarc@suaempresa.com.br**

Depois de alguns dias analisando os relatórios, é possível endurecer a política.

## Passo 4: verifique

Volte à plataforma e use a opção de **verificar registros**. Quando todos os itens ficarem verdes, o domínio está autenticado. A propagação do DNS pode levar de alguns minutos a algumas horas.

Se a validação não for concluída, contate **suporte@nexalo.com.br** com um print da tela de verificação.
