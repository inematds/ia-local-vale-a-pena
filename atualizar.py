#!/usr/bin/env python3
"""Copia dados/precos.json para dentro da calculadora. Rode depois de mudar preço ou nota."""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parent
p = R / "calculadora" / "index.html"
d = json.dumps(json.loads((R / "dados" / "precos.json").read_text(encoding="utf-8")), ensure_ascii=False)
t, n = re.subn(r'(<script id="dados" type="application/json">).*?(</script>)', lambda m: m[1] + d + m[2], p.read_text(encoding="utf-8"), flags=re.S)
assert n == 1, "não achei o bloco de dados na calculadora"
p.write_text(t, encoding="utf-8")
print("calculadora atualizada")
