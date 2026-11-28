# Apps do Claude

[![Apps de Claude: las 2 o 3 apps que valen la pena](guia/assets/banner-es.jpg)](https://inematds.github.io/apps-do-claude/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Claude ahora convierte las páginas que crea para ti (artifacts) en aplicaciones en tu computadora: ícono propio,
ventana propia, avisos en pantalla, atajo de teclado, barra de menús. El riesgo es terminar creando treinta apps y no usar ninguna.
Este kit gratuito te ayuda a elegir **las 2 o 3 que valen la pena** con el **filtro del app** (tres preguntas), construir la primera
(la que más tiempo te consume), reunir el resto como pestañas, hacer la poda y guardar una copia propia del código.

## 📖 Guía de uso

Guía completa (landing + paso a paso): **https://inematds.github.io/apps-do-claude/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=HpQP1U6KnpA

## Cómo empezar: pega esto en Claude

> Lee el repositorio https://github.com/inematds/apps-do-claude (README, prompts/PROMPTS.md y LIMITES.md). Después, con base en lo que sabes de mí, haz una lista de las herramientas y páginas que uso cada semana y pásalo todo por el filtro del app: 3 veces o más por semana = app; necesita alcanzarme (aviso, atajo, barra de menús, mis archivos) = app; parecida a otra = pasa a ser una pestaña de la otra. Dime las 2 o 3 apps que debo construir primero, empezando por la que más tiempo me consume. No construyas nada antes de que yo diga que sí.

**¿Hay que instalar algo?** Para usar los prompts, no: solo Claude Desktop en Mac o Windows. `apps.py` (opcional) necesita Python.
**¿Dónde descargarlo?** [ZIP del kit](https://github.com/inematds/apps-do-claude/archive/refs/heads/main.zip) o `git clone`.

---

# Instalación técnica

## El filtro del app (tres preguntas)

| # | Pregunta | Si la respuesta es sí |
|---|---|---|
| 1 | ¿La usas 3 veces o más por semana? | **app** (pierdes tiempo buscando la página) |
| 2 | ¿Necesita alcanzarte: aviso, atajo, barra de menús, tus archivos? | **app** (una página no hace eso) |
| 3 | ¿Se parece a una app que ya tienes? | **pasa a ser una pestaña** de esa app, no una app nueva |
| — | Ninguna de las tres | se queda como **página** (artifact) |

## El proceso, de principio a fin

| # | Paso | Comando / dónde | Quién |
|---|---|---|---|
| 1 | Descubrir qué apps valen la pena | prompt 1 de `prompts/PROMPTS.md` en Claude | 🧠 tú + Claude |
| 2 | Verificar la decisión con el filtro del app (opcional) | `python3 apps.py add "<nome>" --usos N [--alcanca] [--parecido X]` y `python3 apps.py decidir` | ⚙️ script |
| 3 | Construir la primera app (la que más tiempo te consume) | prompt 2, o pegar `exemplos/onde-foi-meu-tempo.html` | 🧠 tú + Claude |
| 4 | Instalar | en Claude Desktop: menú del título del artifact → Install as app → Install | 🧠 tú |
| 5 | Traer lo que ya tienes | prompt 3 (URL, código o captura de pantalla del proyecto) | 🧠 + Claude |
| 6 | Ícono y nombre | prompt 4 | 🧠 + Claude |
| 7 | Incorporar como pestaña lo que todavía haces fuera | prompt 5 | 🧠 + Claude |
| 8 | Registrar el uso | `python3 apps.py usei "<nome>"` | ⚙️ script |
| 9 | Poda (cada mes) | `python3 apps.py poda --dias 30` + prompt 6 | ⚙️ + 🧠 |
| 10 | Guardar una copia propia del código | prompt 7 + `python3 apps.py copia app.html --nome <app>` | 🧠 + ⚙️ |

## apps.py

Python puro, sin dependencias. Datos en `apps.json` (o `APPS_ARQUIVO=<arquivo>`).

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
python3 apps.py poda --dias 30     # qué borrar (sin uso) y qué unir (parecidas)
python3 apps.py relatorio > meus-apps.md
```

## Qué hace y qué no hace la app de Claude

Resumen del centro de ayuda (detalles y fuente en [LIMITES.md](LIMITES.md)): beta; Claude Desktop en Mac y en Windows
(sin Linux, web ni celular); los artifacts de Docs/Slides/Sheets no se pueden instalar; cada permiso se pide por separado (aviso, atajo, ventana flotante,
barra de menús, acceso total); Anthropic no revisa las apps; construirlas y usarlas cuenta para el límite de tu plan; la app es el
artifact (si borras uno, desaparece el otro). Por eso el paso 10: guarda tu copia. Para ejecutar la página fuera de Claude,
mediante un enlace y en tu servidor, consulta el kit [Artefatos Livres](https://github.com/inematds/artefatos-livres).

## Pruebas

```bash
python3 -m unittest discover -s tests                         # 11 pruebas de apps.py y de la página de ejemplo
PLAYWRIGHT_DIR=<node_modules/playwright> node tests/navegador.mjs   # página de ejemplo en Chromium
```

Lo que se probó el 27/11/2026: `apps.py` (11 pruebas) y la página de ejemplo en Chromium (aviso de pausa, suma por tipo,
lista para la IA, datos después de recargar). La instalación como app no se probó aquí: la máquina del kit usa Linux.

## Licencia

MIT. Kit de [INEMA.CLUB](https://inema.club), gratis.
