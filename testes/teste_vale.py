import contextlib, io, json, re, subprocess, sys, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))
import vale

D = vale.dados()
M, Q = D["modelos"], D["maquinas"]


def roda(*a):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        c = vale.main(list(a))
    return c, s.getvalue()


class Conta(unittest.TestCase):
    def test_equipe_no_opus_da_48_mil_por_ano(self):
        self.assertAlmostEqual(vale.custo(375, 125, 0, M["opus"]) * 12, 48000)

    def test_mesmo_volume_no_deepseek(self):
        self.assertAlmostEqual(vale.custo(375, 125, 0, M["deepseek"]), 131.25)

    def test_sozinho(self):
        self.assertAlmostEqual(vale.custo(15, 5, 0, M["opus"]), 160)

    def test_cache_barateia(self):
        self.assertAlmostEqual(vale.custo(15, 5, 0.9, M["opus"]), 108.7)

    def test_empates_da_equipe_sem_luz(self):
        self.assertAlmostEqual(vale.meses(27800, 4000, 0), 6.95)
        self.assertAlmostEqual(vale.meses(27800, 131.25, 0) / 12, 17.65, places=2)

    def test_luz_maior_que_a_conta_nunca_empata(self):
        self.assertIsNone(vale.meses(1000, 10, 10))

    def test_horas(self):
        self.assertAlmostEqual(vale.horas(375, 125, 0, 2143, 185), 236.3, delta=0.1)
        self.assertIsNone(vale.horas(1, 1, 0, None, None))

    def test_luz_nao_passa_do_mes(self):
        self.assertAlmostEqual(vale.luz(9999, 1000, 1), 730)

    def test_misto(self):
        self.assertAlmostEqual(vale.misto(100, 0, 0.8), 20)


class Barato(unittest.TestCase):
    def test_mistura_usa_o_aberto_mais_barato(self):
        c = {k: vale.custo(15, 5, 0, m) for k, m in M.items()}
        self.assertEqual(vale.mais_barato(c, M), "deepseek")
        self.assertIn("US$ 36,20", roda()[1])


class Veredito(unittest.TestCase):
    def test_quatro_respostas(self):
        self.assertEqual(vale.veredito(800, 1, 1, 36), "nao_da_conta")
        self.assertEqual(vale.veredito(100, 5, 30, 36), "compre")
        self.assertEqual(vale.veredito(100, 7, 300, 36), "troque_o_modelo")
        self.assertEqual(vale.veredito(100, 43, None, 36), "nao_compre")


class Comando(unittest.TestCase):
    def test_sozinho(self):
        c, s = roda()
        self.assertEqual(c, 0)
        self.assertIn("não compre", s)

    def test_equipe(self):
        s = roda("--perfil", "equipe")[1]
        self.assertIn("7,0 meses", s)
        self.assertIn("25,0 anos", s)
        self.assertIn("trocar o modelo", s)

    def test_volume_enorme(self):
        self.assertIn("não dá conta", roda("--entrada", "2000", "--saida", "900", "--maquina", "cluster")[1])

    def test_entradas_ruins(self):
        for a in (["--entrada", "-1", "--saida", "1"], ["--entrada", "nan", "--saida", "1"], ["--entrada", "5"], ["--cache", "120"], ["--entrada", "0", "--saida", "0"]):
            with self.subTest(a), self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                roda(*a)


class Dados(unittest.TestCase):
    def test_todo_modelo_tem_fonte_e_nota(self):
        for m in M.values():
            self.assertTrue(m["fonte"].startswith("https://"))
            self.assertGreater(m["nota"], 0)

    def test_maquina_aponta_para_modelo_aberto(self):
        for q in Q.values():
            self.assertTrue(M[q["modelo"]]["aberto"])


class Pagina(unittest.TestCase):
    HTML = (RAIZ / "calculadora" / "index.html").read_text(encoding="utf-8")

    def test_dados_iguais(self):
        m = re.search(r'<script id="dados" type="application/json">(.*?)</script>', self.HTML, re.S)
        self.assertEqual(json.loads(m.group(1)), D)

    def test_tres_idiomas_com_as_mesmas_chaves(self):
        t = json.loads(re.search(r"^const T=(.*);$", self.HTML, re.M).group(1))
        self.assertEqual(set(t), {"pt", "en", "es"})
        for i in ("en", "es"):
            self.assertEqual(set(t[i]), set(t["pt"]))
            self.assertEqual(set(t[i]["f"]), set(t["pt"]["f"]))

    def test_mesma_conta_que_o_programa(self):
        js = re.search(r"/\*CONTA\*/(.*?)/\*FIM\*/", self.HTML, re.S).group(1)
        casos = [(e, s, c, q) for e, s in ((1, 1), (15, 5), (375, 125), (3000, 1000)) for c in (0, .5, .9) for q in Q]
        prog = f"""const D={json.dumps(D)};{js};console.log(JSON.stringify({json.dumps(casos)}.map(([e,s,c,i])=>{{
          const q=D.maquinas[i],o=custo(e,s,c,D.modelos.opus),a=custo(e,s,c,D.modelos[q.modelo]),h=horas(e,s,c,q.le,q.escreve),l=luz(h,q.watts,.17),
          mc=meses(q.preco,o,l),ma=meses(q.preco,a,l),k=Object.fromEntries(Object.entries(D.modelos).map(([n,m])=>[n,custo(e,s,c,m)]));return[mais_barato(k,D.modelos),o,a,h,l,mc,ma,misto(o,a,.8),veredito(h,mc,ma,36)]}})))"""
        try:
            r = subprocess.run(["node", "-e", prog], capture_output=True, text=True, timeout=30)
        except FileNotFoundError:
            self.skipTest("sem node")
        self.assertEqual(r.returncode, 0, r.stderr)
        for (e, s, c, i), js_ in zip(casos, json.loads(r.stdout), strict=True):
            q = Q[i]
            o, a = vale.custo(e, s, c, M["opus"]), vale.custo(e, s, c, M[q["modelo"]])
            h = vale.horas(e, s, c, q["le"], q["escreve"])
            l = vale.luz(h, q["watts"], .17)
            mc, ma = vale.meses(q["preco"], o, l), vale.meses(q["preco"], a, l)
            self.assertEqual(vale.mais_barato({k: vale.custo(e, s, c, m) for k, m in M.items()}, M), js_[0])
            for x, y in zip([o, a, h, l, mc, ma, vale.misto(o, a, .8)], js_[1:]):
                self.assertEqual(x is None, y is None)
                if x is not None:
                    self.assertAlmostEqual(x, y, places=6)
            self.assertEqual(vale.veredito(h, mc, ma, 36), js_[-1])


if __name__ == "__main__":
    unittest.main()
