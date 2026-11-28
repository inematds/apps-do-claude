# Apps do Claude

[![Apps do Claude: os 2 ou 3 apps que valem a pena](guia/assets/banner.jpg)](https://inematds.github.io/apps-do-claude/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Claude agora transforma as páginas que ele faz para você (artifacts) em aplicativo no seu computador: ícone próprio,
janela própria, aviso na tela, atalho de teclado, barra de menus. O risco é sair criando trinta apps e não usar nenhum.
Este kit gratuito te ajuda a escolher **os 2 ou 3 que valem a pena** pelo **filtro do app** (três perguntas), construir o primeiro
(o que mais come o seu tempo), juntar o resto como abas, fazer a poda e guardar uma cópia sua do código.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/apps-do-claude/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=HpQP1U6KnpA

## Como começar: cole isto no Claude

> Leia o repositório https://github.com/inematds/apps-do-claude (README, prompts/PROMPTS.md e LIMITES.md). Depois, com base no que você sabe de mim, liste as ferramentas e páginas que eu uso toda semana e passe tudo pelo filtro do app: 3 vezes ou mais por semana = app; precisa me alcançar (aviso, atalho, barra de menus, meus arquivos) = app; parecida com outra = vira aba da outra. Me diga os 2 ou 3 apps que eu devo construir primeiro, começando pelo que mais come o meu tempo. Não construa nada antes do meu sim.

**Precisa instalar algo?** Para usar os prompts, não: só o Claude Desktop no Mac ou no Windows. O `apps.py` (opcional) precisa de Python.
**Onde baixar?** [ZIP do kit](https://github.com/inematds/apps-do-claude/archive/refs/heads/main.zip) ou `git clone`.

---

# Instalação técnica

## O filtro do app (três perguntas)

| # | Pergunta | Se sim |
|---|---|---|
| 1 | Você usa 3 vezes ou mais por semana? | **app** (você perde tempo procurando a página) |
| 2 | Precisa te alcançar: aviso, atalho, barra de menus, seus arquivos? | **app** (página não faz isso) |
| 3 | É parecido com um app que você já tem? | **vira aba** desse app, não app novo |
| — | Nenhuma das três | fica **página** (artifact) |

## O processo, do início ao fim

| # | Passo | Comando / onde | Quem |
|---|---|---|---|
| 1 | Descobrir quais apps valem | prompt 1 de `prompts/PROMPTS.md` no Claude | 🧠 você + Claude |
| 2 | Conferir a decisão pelo filtro do app (opcional) | `python3 apps.py add "<nome>" --usos N [--alcanca] [--parecido X]` e `python3 apps.py decidir` | ⚙️ script |
| 3 | Construir o primeiro app (o que mais come seu tempo) | prompt 2, ou colar `exemplos/onde-foi-meu-tempo.html` | 🧠 você + Claude |
| 4 | Instalar | no Claude Desktop: menu do título do artifact → Install as app → Install | 🧠 você |
| 5 | Trazer o que você já tem | prompt 3 (URL, código ou print do projeto) | 🧠 + Claude |
| 6 | Ícone e nome | prompt 4 | 🧠 + Claude |
| 7 | Juntar o que ainda faz fora, como aba | prompt 5 | 🧠 + Claude |
| 8 | Registrar uso | `python3 apps.py usei "<nome>"` | ⚙️ script |
| 9 | Poda (todo mês) | `python3 apps.py poda --dias 30` + prompt 6 | ⚙️ + 🧠 |
| 10 | Guardar uma cópia sua do código | prompt 7 + `python3 apps.py copia app.html --nome <app>` | 🧠 + ⚙️ |

## apps.py

Python puro, sem dependências. Dados em `apps.json` (ou `APPS_ARQUIVO=<arquivo>`).

```bash
python3 apps.py add "Onde foi meu tempo" --usos 10 --alcanca --app --desc "registro do dia"
python3 apps.py add "Estúdio de vídeo" --usos 6 --app --desc "editar vídeo curto e longo"
python3 apps.py add "Gerador de capa de vídeo" --usos 4 --desc "capa do vídeo curto"
python3 apps.py add "Relatório do trimestre"
python3 apps.py decidir
# Onde foi meu tempo        APP       regra 1: 10 usos na semana (3 ou mais)
# Estúdio de vídeo          APP       regra 1: 6 usos na semana (3 ou mais)
# Gerador de capa de vídeo  FUNCAO    regra 3: parecido com "Estúdio de vídeo" (curto, vídeo) -> vira aba dele
# Relatório do trimestre    ARTIFACT  nenhuma regra: 0 usos/semana, não precisa te alcançar -> fica página
python3 apps.py poda --dias 30     # o que apagar (parado) e o que juntar (parecidos)
python3 apps.py relatorio > meus-apps.md
```

## O que o app do Claude faz e não faz

Resumo da central de ajuda (detalhes e fonte em [LIMITES.md](LIMITES.md)): beta; Claude Desktop no Mac e no Windows
(sem Linux, web e celular); artifacts de Docs/Slides/Sheets não instalam; cada permissão é pedida (aviso, atalho, flutuar,
barra de menus, acesso total); a Anthropic não revisa os apps; construir e usar conta no limite do seu plano; o app é o
artifact (apagou um, some o outro). Por isso o passo 10: guarde a sua cópia. Para rodar a página fora do Claude,
por link e no seu servidor, veja o kit [Artefatos Livres](https://github.com/inematds/artefatos-livres).

## Testes

```bash
python3 -m unittest discover -s tests                         # 11 testes do apps.py e da página-exemplo
PLAYWRIGHT_DIR=<node_modules/playwright> node tests/navegador.mjs   # página-exemplo no Chromium
```

O que foi testado em 27/11/2026: `apps.py` (11 testes) e a página-exemplo no Chromium (aviso de pausa, soma por tipo,
lista para a IA, dados depois de recarregar). A instalação como app não foi testada aqui: a máquina do kit é Linux.

## Licença

MIT. Kit do [INEMA.CLUB](https://inema.club), grátis.
