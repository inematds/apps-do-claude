"""Testes do apps.py: python3 -m unittest discover -s tests"""
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
APPS = RAIZ / "apps.py"


def rodar(pasta, *args, hoje="2026-11-27"):
    env = dict(os.environ, APPS_ARQUIVO=str(Path(pasta) / "apps.json"), APPS_HOJE=hoje)
    r = subprocess.run([sys.executable, str(APPS), *args], cwd=pasta, env=env,
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


class TestRegras(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def test_regra1_tres_usos_vira_app(self):
        rodar(self.d, "add", "Painel de vendas", "--usos", "5")
        _, out = rodar(self.d, "decidir")
        self.assertIn("APP", out)
        self.assertIn("regra 1", out)

    def test_regra2_alcanca_vira_app(self):
        rodar(self.d, "add", "Lembrete de pausa", "--usos", "1", "--alcanca")
        _, out = rodar(self.d, "decidir")
        self.assertIn("regra 2", out)

    def test_regra3_parecido_vira_funcao(self):
        rodar(self.d, "add", "Estúdio de vídeo", "--usos", "7", "--app")
        rodar(self.d, "add", "Gerador de capa", "--usos", "4", "--parecido", "Estúdio de vídeo")
        _, out = rodar(self.d, "decidir")
        self.assertIn("FUNCAO", out)
        self.assertIn("Estúdio de vídeo", out.split("Gerador de capa")[1])

    def test_regra3_detecta_parecido_pelas_palavras(self):
        rodar(self.d, "add", "Editor de vídeo curto", "--usos", "6", "--app")
        rodar(self.d, "add", "Cortes de vídeo curto", "--usos", "3")
        _, out = rodar(self.d, "decidir")
        linha = [l for l in out.splitlines() if l.startswith("Cortes")][0]
        self.assertIn("FUNCAO", linha)

    def test_nada_fica_pagina(self):
        rodar(self.d, "add", "Relatório do trimestre", "--usos", "0")
        _, out = rodar(self.d, "decidir")
        self.assertIn("ARTIFACT", out)

    def test_aviso_mais_de_tres_apps(self):
        for n in ["A1 alfa", "B2 beta", "C3 gama", "D4 delta"]:
            rodar(self.d, "add", n, "--usos", "5")
        _, out = rodar(self.d, "decidir")
        self.assertIn("mais de 3 apps", out)

    def test_usei_conta_semana(self):
        rodar(self.d, "add", "Foco", "--usos", "0")
        for dia in ["2026-11-24", "2026-11-25", "2026-11-27"]:
            rodar(self.d, "usei", "Foco", hoje=dia)
        _, out = rodar(self.d, "decidir")
        self.assertIn("3 usos", out)
        # uso de 10 dias atrás não conta
        _, out = rodar(self.d, "decidir", hoje="2026-12-07")
        self.assertIn("ARTIFACT", out)

    def test_poda_apaga_parado_e_junta_parecidos(self):
        rodar(self.d, "add", "Notas de reunião", "--desc", "ata da equipe", hoje="2026-10-01")
        rodar(self.d, "add", "Resumo de reunião semanal", "--desc", "ata curta", hoje="2026-11-26")
        rodar(self.d, "usei", "Resumo de reunião semanal", hoje="2026-11-26")
        _, out = rodar(self.d, "poda", "--dias", "30")
        apagar = out.split("JUNTAR")[0]
        self.assertIn("Notas de reunião", apagar)
        self.assertNotIn("Resumo de reunião semanal", apagar)
        self.assertIn("Notas de reunião + Resumo de reunião semanal", out)

    def test_copia_versiona(self):
        html = Path(self.d) / "app.html"
        html.write_text("<h1>v1</h1>")
        rodar(self.d, "copia", str(html), "--nome", "foco")
        html.write_text("<h1>v2</h1>")
        rodar(self.d, "copia", str(html), "--nome", "foco")
        pasta = Path(self.d) / "copias" / "foco"
        self.assertEqual(len(list(pasta.glob("v*.html"))), 2)
        self.assertEqual((pasta / "atual.html").read_text(), "<h1>v2</h1>")

    def test_duplicado_recusa(self):
        rodar(self.d, "add", "X teste")
        code, out = rodar(self.d, "add", "X teste")
        self.assertNotEqual(code, 0)

    def test_exemplo_html_existe_e_tem_botao_e_aviso(self):
        h = (RAIZ / "exemplos" / "onde-foi-meu-tempo.html").read_text(encoding="utf-8")
        self.assertIn("Notification", h)
        self.assertIn("localStorage", h)
        self.assertNotIn("http://", h.replace("http://www.w3.org", ""))


if __name__ == "__main__":
    unittest.main()
