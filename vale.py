#!/usr/bin/env python3
"""IA local vale a pena? Compara comprar a máquina, usar o modelo aberto pela internet e misturar os dois com o Claude.

Só biblioteca padrão. Não usa a internet, não baixa modelo e não chama IA.
"""
import argparse, json, math, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HORAS_MES = 730


def dados():
    return json.loads((AQUI / "dados" / "precos.json").read_text(encoding="utf-8"))


def num(x, casas=0):
    return f"{x:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


# ---------- conta (a calculadora repete estas funções; o teste compara as duas) ----------
def custo(entrada, saida, cache, p):
    """US$ por mês. entrada e saida em milhões de tokens; cache = fração da entrada relida do cache (0 a 1)."""
    return entrada * ((1 - cache) * p["entrada"] + cache * p["cache"]) + saida * p["saida"]


def horas(entrada, saida, cache, le, escreve):
    """Horas de máquina por mês. Sem a velocidade de leitura, conta só a escrita (fica otimista)."""
    if not escreve:
        return None
    h = saida * 1e6 / escreve / 3600
    return h + (entrada * (1 - cache) * 1e6 / le / 3600 if le else 0)


def luz(h, watts, kwh):
    return min(h or 0, HORAS_MES) * watts / 1000 * kwh


def meses(preco, conta_mes, luz_mes):
    """Meses até a máquina empatar com a conta que ela substitui. None = nunca."""
    sobra = conta_mes - luz_mes
    return preco / sobra if sobra > 0 else None


def misto(caro, barato, facil):
    """Parte fácil (0 a 1) no modelo barato, o resto no caro."""
    return caro * (1 - facil) + barato * facil


def mais_barato(custos, modelos):
    """O modelo aberto que custa menos pela internet neste uso: é ele que entra na mistura."""
    return min((k for k in modelos if modelos[k]["aberto"]), key=custos.get)


def veredito(h, m_caro, m_aberto, vida):
    if h is not None and h > HORAS_MES:
        return "nao_da_conta"
    if m_aberto is not None and m_aberto <= vida:
        return "compre"
    if m_caro is not None and m_caro <= vida:
        return "troque_o_modelo"
    return "nao_compre"


FRASES = {
    "nao_da_conta": "Esta máquina não dá conta do seu volume, nem ligada o mês inteiro.",
    "compre": "A máquina se paga até contra o mesmo modelo pela internet. Vale estudar a compra.",
    "troque_o_modelo": "A economia vem de trocar o modelo, não de comprar a máquina: o mesmo modelo pela internet custa bem menos.",
    "nao_compre": "Para economizar, não compre. Ela só se justifica por outro motivo, como sigilo ou uso sem internet.",
}


def tempo(m):
    if m is None:
        return "nunca"
    return f"{num(m, 1)} meses" if m < 24 else f"{num(m / 12, 1)} anos"


# ---------- comando ----------
def positivo(t):
    try:
        x = float(t.replace(",", "."))
    except ValueError:
        x = math.nan
    if not (math.isfinite(x) and x >= 0):
        raise argparse.ArgumentTypeError(f"use um número a partir de zero, não {t!r}")
    return x


def porcento(t):
    x = positivo(t)
    if x > 100:
        raise argparse.ArgumentTypeError("use de 0 a 100")
    return x / 100


def main(argv=None):
    d = dados()
    ap = argparse.ArgumentParser(description="IA local vale a pena? Faça a conta antes de comprar a máquina.")
    ap.add_argument("--perfil", choices=d["perfis"], help="exemplo pronto: sozinho ou equipe (padrão: sozinho)")
    ap.add_argument("--entrada", type=positivo, help="milhões de tokens enviados por mês")
    ap.add_argument("--saida", type=positivo, help="milhões de tokens recebidos por mês")
    ap.add_argument("--cache", type=porcento, default=0.0, metavar="%", help="quanto da entrada é releitura, de 0 a 100 (padrão 0)")
    ap.add_argument("--maquina", choices=d["maquinas"])
    ap.add_argument("--preco", type=positivo, help="preço da máquina em US$ (o seu orçamento vence o do kit)")
    ap.add_argument("--watts", type=positivo)
    ap.add_argument("--kwh", type=positivo, default=0.17, help="US$ por kWh (padrão 0,17)")
    ap.add_argument("--facil", type=porcento, default=0.8, metavar="%", help="parte do trabalho que vai para o modelo barato (padrão 80)")
    ap.add_argument("--anos", type=positivo, default=3, help="em quantos anos a máquina precisa se pagar (padrão 3)")
    a = ap.parse_args(argv)
    if a.perfil is None and (a.entrada is None) != (a.saida is None):
        ap.error("informe --entrada e --saida juntas")
    pf = d["perfis"][a.perfil or "sozinho"]
    E = pf["entrada"] if a.entrada is None else a.entrada
    S = pf["saida"] if a.saida is None else a.saida
    if E + S == 0:
        ap.error("com uso zero não há conta para comparar")
    q = dict(d["maquinas"][a.maquina or pf["maquina"]])
    q["preco"] = q["preco"] if a.preco is None else a.preco
    q["watts"] = q["watts"] if a.watts is None else a.watts
    M = d["modelos"]
    aberto = M[q["modelo"]]
    c = {k: custo(E, S, a.cache, p) for k, p in M.items()}
    h = horas(E, S, a.cache, q["le"], q["escreve"])
    l = luz(h, q["watts"], a.kwh)
    mc, ma = meses(q["preco"], c["opus"], l), meses(q["preco"], c[q["modelo"]], l)

    print(f"Uso: {num(E, 1)} milhões de tokens enviados e {num(S, 1)} milhões recebidos por mês; {num(a.cache * 100)}% da entrada é releitura\n")
    print("1) Pela internet, por mês")
    for k, p in M.items():
        print(f"   {p['nome']:<26} US$ {num(c[k], 2):>10}   nota {p['nota']}")
    print(f"\n2) Comprando: {q['nome']}, US$ {num(q['preco'])}, rodando {aberto['nome']}")
    print(f"   Trabalho no mês: {num(h)} de {HORAS_MES} horas" + ("" if q["le"] else " (só a escrita; leitura não publicada)") + f" · luz US$ {num(l, 2)}")
    print(f"   Empata com o Claude Opus 5.6 em: {tempo(mc)}")
    print(f"   Empata com o {aberto['nome']} pela internet em: {tempo(ma)}")
    b = mais_barato(c, M)
    print(f"\n3) Misturando: {num(a.facil * 100)}% no {M[b]['nome']} pela internet, o resto no Opus 5.6")
    mx = misto(c["opus"], c[b], a.facil)
    print(f"   US$ {num(mx, 2)} por mês, {num((1 - mx / c['opus']) * 100)}% a menos que tudo no Opus")
    print(f"\n→ {FRASES[veredito(h, mc, ma, a.anos * 12)]}")
    print(f"\nNota: Artificial Analysis Intelligence Index, esforço máximo. {aberto.get('obs', '').capitalize()}. {q['obs'].capitalize()}.")
    print(f"Preços lidos em {'/'.join(reversed(d['conferido_em'].split('-')))}; eles mudam. Fontes em dados/precos.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
