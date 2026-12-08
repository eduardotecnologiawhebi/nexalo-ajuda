---
titulo: "Como configurar um domínio de envio de e-mail com SPF, DKIM e DMARC"
categoria: email
descricao: "Autentique o domínio da sua subconta no DNS com SPF, DKIM e DMARC para melhorar a entregabilidade."
atualizado: 2026-12-08
rascunho: true
---

Configurar **SPF**, **DKIM** e **DMARC** comprova que a Nexalo tem autorização para enviar e-mails em nome do domínio da sua empresa.

## Como configurar os registros no DNS

1. Abra as configurações de e-mail ou domínios de envio da sua subconta na Nexalo e adicione o domínio remetente [REVISAR].
2. Copie os registros **SPF** e **DKIM** exibidos pela plataforma para o seu domínio [REVISAR].
3. Acesse o painel do provedor onde o DNS do domínio é gerenciado (como Registro.br, Cloudflare ou similar).
4. Publique os registros **SPF** e **DKIM** solicitados, respeitando o tipo de registro e o nome de host indicados [REVISAR].
5. Crie ou atualize um registro **DMARC** no DNS com uma política inicial de monitoramento, ajustando conforme a orientação da sua equipe técnica [REVISAR].
6. Volte à Nexalo e acione a verificação do domínio após a propagação do DNS [REVISAR].

A propagação de DNS pode levar algumas horas. Se a validação não for concluída, contate **suporte@nexalo.com.br**.
