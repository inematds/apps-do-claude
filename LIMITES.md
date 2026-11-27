# O que o app do Claude faz e não faz (fonte oficial)

Fonte: central de ajuda do Claude, "Install an artifact as an app" (support.claude.com/en/articles/18516354),
lida em 27/11/2026. Recurso em **beta**: confira a página antes de decidir.

| Ponto | O que vale hoje |
|---|---|
| Onde roda | Claude Desktop no **Mac** e no **Windows**. Não existe no Linux, na web nem no celular. |
| Como instala | menu do título do artifact (ou botão direito) → Install as app → Install. Também em Share. O artifact pode ter o próprio botão de instalar. |
| Onde fica o app | Mac: pasta "Claude Apps" em Aplicativos, Dock (Options › Keep in Dock) e Spotlight. Windows: menu Iniciar (pasta Claude Apps) ou atalho na área de trabalho |
| Não aparece a opção | atualizar o Claude Desktop; em Team/Enterprise, o dono da conta precisa ligar |
| O que não instala | artifacts de modelo (Docs, Slides, Sheets), artifacts antigos e live artifacts do Cowork |
| Permissões (cada uma pede "permitir") | notificação enquanto você usa outros apps; atalho de teclado; flutuar sobre as janelas; ícone na barra de menus; **acesso total** (rodar programas, ler, mudar e apagar arquivos) |
| Revisão | a Anthropic **não revisa** os apps antes de você instalar: acesso total só se você confia em quem escreveu |
| Fechar a janela | app com ícone na barra de menus/bandeja continua rodando (sair: Cmd+Q no Mac, Exit no Windows) |
| Custo | construir e cada pedido do app ao Claude contam no **limite de uso do seu plano** |
| Desinstalar | File › Apps › Uninstall. Tira as permissões; o artifact continua |
| Artifact apagado ou não compartilhado | o Claude oferece desinstalar; programas que o app abriu param (até ~20 min) |
| Atualizar | o app é o artifact: mudou o artifact, mudou o app |

**Inquilino, não dono.** O app mora na sua conta do Claude. Guarde uma cópia do código (prompt 7 e `apps.py copia`).
Para a página rodar fora do Claude, por link, no seu servidor: https://github.com/inematds/artefatos-livres.

**O que este kit testou (27/11/2026):** o `apps.py` (testes automáticos) e a página-exemplo no navegador.
A instalação como app em si não foi testada aqui: a máquina do kit é Linux, onde o recurso não existe.
