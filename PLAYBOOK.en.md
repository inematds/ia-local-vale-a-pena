# Playbook: Is Local AI Worth It?, from an empty folder to a working kit

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

What you build: a calculator that tells you whether an AI machine pays for itself, compared with the expensive model and with the same open model over the internet.

## 1. The folder

```
meu-kit/
├── dados/precos.json       prices, scores, and machines, with source and date
├── vale.py                 the math and the command
├── atualizar.py            pushes the data to the page
├── calculadora/index.html  the same math in the browser
└── testes/teste_vale.py
```

```bash
mkdir -p meu-kit/{dados,calculadora,testes} && cd meu-kit && git init
```

## 2. The numbers, before the code

| Field | Where to find it |
|---|---|
| `entrada`, `cache`, `saida` | each model's official pricing page, per million tokens |
| `nota` | an independent index, always the same version and the same effort |
| `preco`, `watts` | the store and the machine's spec sheet |
| `le`, `escreve` | measured tokens per second, with the number of concurrent requests |

Rule: an unpublished speed stays `null`, and the program warns you that the math is optimistic.

**Prompt for your AI:**

```
Open the official pricing pages for the models I mention and build dados/precos.json with entrada, cache, saida, nota, and fonte.
Tell me the date you read them. If a number isn't on the page, use null and let me know. Don't estimate.
```

## 3. The math

```
monthly cost  = input × ((1 − cache) × price + cache × cache price) + output × price
monthly hours = output ÷ write speed + new input ÷ read speed
payback       = machine price ÷ (internet bill − electricity)
```

Calculate the payback twice: against the expensive model and against the same open model over the internet. The second one is what most comparisons leave out.

```
hours > 730                                  → can't keep up
payback against the open model ≤ 3 years     → buy
only payback against the expensive ≤ 3 years → switch models
neither one                                  → don't buy
```

**Prompt:**

```
Write vale.py using only the standard library, with the functions custo, horas, luz, meses, misto, aluguel, and veredito kept separate from the command.
Accept --perfil, --entrada, --saida, --cache, --maquina, --preco, --watts, --kwh, --facil, --aluguel, --ligada, and --anos. Reject negative numbers.
```

## 4. The page

Copy the functions into the JavaScript, between `/*CONTA*/` and `/*FIM*/`, and keep the data in a JSON block. `python3 atualizar.py` syncs the two.

## 5. Tests

```bash
python3 -m unittest discover -s testes -p 'teste_*.py'
```

Cases you can't skip: the team's annual bill comes to $48,000; electricity higher than the bill never breaks even; each of the four answers shows up; the page and the program give the same result across 60 combinations.

## 6. New prices

1. Edit `dados/precos.json` (the numbers and `conferido_em`).
2. Run `python3 atualizar.py` and the tests; update the expected values that changed.
3. Reread the texts that contain numbers: the guide, the README, and the calculator's note.

No scheduling needed: run it when a new model or price comes out.

```
pricing page → dados/precos.json → vale.py ─┐
                               └→ atualizar.py → calculator → your decision
```
