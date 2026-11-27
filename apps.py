#!/usr/bin/env python3
"""apps.py — decide quais páginas do Claude viram app, registra uso e faz a poda.

Python puro, sem dependências. Os dados ficam em apps.json (ou no arquivo de APPS_ARQUIVO).

O filtro do app — três perguntas (app × artifact):
  1. usa 3 vezes ou mais por semana            -> app
  2. precisa te alcançar (aviso, atalho, barra
     de menus, seus arquivos)                   -> app
  3. parecido com um app que você já tem        -> vira FUNÇÃO (aba) desse app, não app novo
  nada disso                                    -> fica artifact (página)

Comandos:
  add NOME [--usos N] [--alcanca] [--parecido APP] [--desc TEXTO] [--app]
  usei NOME                    registra um uso hoje
  decidir                      veredito de cada item pelo filtro do app
  poda [--dias 30]             o que juntar e o que apagar
  copia ARQUIVO.html --nome N  guarda uma cópia datada do código do app (copias/N/)
  relatorio                    resumo em Markdown
"""
import argparse
import datetime as dt
import json
import os
import re
import shutil
import sys
from pathlib import Path

ARQ = Path(os.environ.get("APPS_ARQUIVO", "apps.json"))
VAZIAS = set("de da do das dos e o a os as um uma para por com no na nos nas em meu minha".split())


def hoje():
    return os.environ.get("APPS_HOJE") or dt.date.today().isoformat()


def carregar():
    if ARQ.exists():
        return json.loads(ARQ.read_text(encoding="utf-8"))
    return {"itens": []}


def salvar(d):
    ARQ.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def achar(d, nome):
    for it in d["itens"]:
        if it["nome"].lower() == nome.lower():
            return it
    return None


def palavras(it):
    txt = f'{it["nome"]} {it.get("desc", "")}'.lower()
    return {p for p in re.findall(r"[a-zà-ú0-9]+", txt) if len(p) > 2 and p not in VAZIAS}


def usos_semana(it):
    """Usos nos últimos 7 dias pelo registro; se não houver registro, o número declarado."""
    reg = it.get("usos_datas", [])
    if reg:
        fim = dt.date.fromisoformat(hoje())
        ini = fim - dt.timedelta(days=6)
        return sum(1 for x in reg if ini <= dt.date.fromisoformat(x) <= fim)
    return it.get("usos_semana", 0)


def veredito(it, d):
    # só compara com apps cadastrados ANTES deste item: o mais antigo fica, o novo vira aba dele
    pos = d["itens"].index(it)
    apps = [x for x in d["itens"][:pos] if x.get("e_app")]
    alvo = it.get("parecido")
    if alvo and achar(d, alvo) and achar(d, alvo).get("e_app"):
        return "funcao", f'regra 3: parecido com "{achar(d, alvo)["nome"]}" -> vira aba dele'
    for a in apps:  # parecido detectado pelas palavras
        comum = palavras(it) & palavras(a)
        if len(comum) >= 2:
            return "funcao", f'regra 3: parecido com "{a["nome"]}" ({", ".join(sorted(comum))}) -> vira aba dele'
    u = usos_semana(it)
    if u >= 3:
        return "app", f"regra 1: {u} usos na semana (3 ou mais)"
    if it.get("alcanca"):
        return "app", "regra 2: precisa te alcançar (aviso, atalho, barra de menus ou arquivos)"
    return "artifact", f"nenhuma regra: {u} usos/semana, não precisa te alcançar -> fica página"


def cmd_add(a):
    d = carregar()
    if achar(d, a.nome):
        sys.exit(f'já existe: {a.nome}')
    d["itens"].append({
        "nome": a.nome, "desc": a.desc or "", "usos_semana": a.usos, "alcanca": a.alcanca,
        "parecido": a.parecido, "e_app": a.app, "criado": hoje(), "usos_datas": [],
    })
    salvar(d)
    print(f"ok: {a.nome}")


def cmd_usei(a):
    d = carregar()
    it = achar(d, a.nome) or sys.exit(f"não achei: {a.nome}")
    it.setdefault("usos_datas", []).append(hoje())
    salvar(d)
    print(f'{it["nome"]}: {usos_semana(it)} usos nos últimos 7 dias')


def cmd_decidir(a):
    d = carregar()
    if not d["itens"]:
        print("lista vazia: use  apps.py add <nome>")
        return
    conta = {"app": 0, "funcao": 0, "artifact": 0}
    for it in d["itens"]:
        v, por = veredito(it, d)
        conta[v] += 1
        print(f'{it["nome"]:<28} {v.upper():<9} {por}')
    print(f'\napps: {conta["app"]} · viram função: {conta["funcao"]} · ficam página: {conta["artifact"]}')
    if conta["app"] > 3:
        print("atenção: mais de 3 apps. Comece pelos 2 ou 3 que mais comem o seu tempo.")


def cmd_poda(a):
    d = carregar()
    fim = dt.date.fromisoformat(hoje())
    apagar, juntar = [], []
    for it in d["itens"]:
        datas = it.get("usos_datas", [])
        ultimo = max(datas) if datas else it.get("criado", hoje())
        parado = (fim - dt.date.fromisoformat(ultimo)).days
        if parado >= a.dias:
            apagar.append((it["nome"], parado))
    itens = d["itens"]
    for i in range(len(itens)):
        for j in range(i + 1, len(itens)):
            comum = palavras(itens[i]) & palavras(itens[j])
            if len(comum) >= 2:
                juntar.append((itens[i]["nome"], itens[j]["nome"], sorted(comum)))
    print(f"APAGAR (sem uso há {a.dias}+ dias):")
    for n, p in apagar:
        print(f"  {n} ({p} dias parado)")
    if not apagar:
        print("  nada")
    print("JUNTAR (parecidos: vire um app com abas):")
    for x, y, c in juntar:
        print(f"  {x} + {y}  [{', '.join(c)}]")
    if not juntar:
        print("  nada")


def cmd_copia(a):
    src = Path(a.arquivo)
    if not src.exists():
        sys.exit(f"não achei: {src}")
    pasta = Path(a.para) / a.nome
    pasta.mkdir(parents=True, exist_ok=True)
    n = len(list(pasta.glob("v*.html"))) + 1
    dst = pasta / f"v{n}-{hoje()}.html"
    shutil.copy2(src, dst)
    shutil.copy2(src, pasta / "atual.html")
    print(f"cópia guardada: {dst}")


def cmd_relatorio(a):
    d = carregar()
    print(f"# Meus apps do Claude — {hoje()}\n")
    print("| Item | Usos/semana | Te alcança? | Veredito | Por quê |")
    print("|---|---|---|---|---|")
    for it in d["itens"]:
        v, por = veredito(it, d)
        print(f'| {it["nome"]} | {usos_semana(it)} | {"sim" if it.get("alcanca") else "não"} | {v} | {por} |')


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("add"); x.add_argument("nome"); x.add_argument("--usos", type=int, default=0)
    x.add_argument("--alcanca", action="store_true"); x.add_argument("--parecido")
    x.add_argument("--desc"); x.add_argument("--app", action="store_true", help="já está instalado como app")
    x.set_defaults(f=cmd_add)
    x = s.add_parser("usei"); x.add_argument("nome"); x.set_defaults(f=cmd_usei)
    x = s.add_parser("decidir"); x.set_defaults(f=cmd_decidir)
    x = s.add_parser("poda"); x.add_argument("--dias", type=int, default=30); x.set_defaults(f=cmd_poda)
    x = s.add_parser("copia"); x.add_argument("arquivo"); x.add_argument("--nome", required=True)
    x.add_argument("--para", default="copias"); x.set_defaults(f=cmd_copia)
    x = s.add_parser("relatorio"); x.set_defaults(f=cmd_relatorio)
    a = p.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
