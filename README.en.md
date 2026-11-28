# Claude Apps

[![Claude Apps: the 2 or 3 apps that are worth it](guia/assets/banner-en.jpg)](https://inematds.github.io/apps-do-claude/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Claude can now turn the pages it makes for you (artifacts) into an app on your computer: its own icon,
its own window, on-screen notifications, a keyboard shortcut, the menu bar. The risk is creating thirty apps and using none.
This free kit helps you choose **the 2 or 3 that are worth it** using the **app filter** (three questions), build the first one
(the one that eats up most of your time), bring the rest together as tabs, prune, and keep your own copy of the code.

## 📖 User guide

Full guide (landing page + step by step): **https://inematds.github.io/apps-do-claude/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=HpQP1U6KnpA

## How to start: paste this into Claude

> Read the repository https://github.com/inematds/apps-do-claude (README, prompts/PROMPTS.md and LIMITES.md). Then, based on what you know about me, list the tools and pages I use every week and run all of them through the app filter: 3 or more times a week = app; needs to reach me (notification, shortcut, menu bar, my files) = app; similar to another one = becomes a tab of that one. Tell me the 2 or 3 apps I should build first, starting with the one that eats up most of my time. Don't build anything before I say yes.

**Do you need to install anything?** To use the prompts, no: just Claude Desktop on Mac or Windows. `apps.py` (optional) requires Python.
**Where to download?** [Kit ZIP](https://github.com/inematds/apps-do-claude/archive/refs/heads/main.zip) or `git clone`.

---

# Technical setup

## The app filter (three questions)

| # | Question | If yes |
|---|---|---|
| 1 | Do you use it 3 or more times a week? | **app** (you waste time looking for the page) |
| 2 | Does it need to reach you: notification, shortcut, menu bar, your files? | **app** (a page can't do that) |
| 3 | Is it similar to an app you already have? | **becomes a tab** of that app, not a new app |
| — | None of the three | stays a **page** (artifact) |

## The process, from start to finish

| # | Step | Command / where | Who |
|---|---|---|---|
| 1 | Find out which apps are worth it | prompt 1 from `prompts/PROMPTS.md` in Claude | 🧠 you + Claude |
| 2 | Check the decision with the app filter (optional) | `python3 apps.py add "<nome>" --usos N [--alcanca] [--parecido X]` and `python3 apps.py decidir` | ⚙️ script |
| 3 | Build the first app (the one that eats up most of your time) | prompt 2, or paste `exemplos/onde-foi-meu-tempo.html` | 🧠 you + Claude |
| 4 | Install | in Claude Desktop: artifact title menu → Install as app → Install | 🧠 you |
| 5 | Bring in what you already have | prompt 3 (URL, code or screenshot of the project) | 🧠 + Claude |
| 6 | Icon and name | prompt 4 | 🧠 + Claude |
| 7 | Add what you still do elsewhere, as a tab | prompt 5 | 🧠 + Claude |
| 8 | Log usage | `python3 apps.py usei "<nome>"` | ⚙️ script |
| 9 | Pruning (every month) | `python3 apps.py poda --dias 30` + prompt 6 | ⚙️ + 🧠 |
| 10 | Keep your own copy of the code | prompt 7 + `python3 apps.py copia app.html --nome <app>` | 🧠 + ⚙️ |

## apps.py

Pure Python, no dependencies. Data in `apps.json` (or `APPS_ARQUIVO=<arquivo>`).

```bash
python3 apps.py add "Onde foi meu tempo" --usos 10 --alcanca --app --desc "registro do dia"
python3 apps.py add "Estúdio de vídeo" --usos 6 --app --desc "editar vídeo curto e longo"
python3 apps.py add "Gerador de capa de vídeo" --usos 4 --desc "capa do vídeo curto"
python3 apps.py add "Relatório do trimestre"
python3 apps.py decidir
# Onde foi meu tempo        APP       rule 1: 10 uses per week (3 or more)
# Estúdio de vídeo          APP       rule 1: 6 uses per week (3 or more)
# Gerador de capa de vídeo  FUNCAO    rule 3: similar to "Estúdio de vídeo" (curto, vídeo) -> becomes a tab of it
# Relatório do trimestre    ARTIFACT  no rule: 0 uses/week, doesn't need to reach you -> stays a page
python3 apps.py poda --dias 30     # what to delete (unused) and what to merge (similar)
python3 apps.py relatorio > meus-apps.md
```

## What the Claude app does and doesn't do

Summary from the help center (details and source in [LIMITES.md](LIMITES.md)): beta; Claude Desktop on Mac and Windows
(no Linux, web or mobile); Docs/Slides/Sheets artifacts can't be installed; each permission is requested (notification, shortcut, floating,
menu bar, full access); Anthropic does not review the apps; building and using them counts toward your plan limit; the app is the
artifact (delete one and the other goes too). Hence step 10: keep your own copy. To run the page outside Claude,
via a link and on your own server, see the [Artefatos Livres](https://github.com/inematds/artefatos-livres) kit.

## Tests

```bash
python3 -m unittest discover -s tests                         # 11 tests for apps.py and the example page
PLAYWRIGHT_DIR=<node_modules/playwright> node tests/navegador.mjs   # example page in Chromium
```

What was tested on 27/11/2026 (November 27, 2026): `apps.py` (11 tests) and the example page in Chromium (break reminder, totals by type,
list for the AI, data after reloading). Installing it as an app was not tested here: the kit's machine runs Linux.

## License

MIT. A free kit from [INEMA.CLUB](https://inema.club).
