# IA Local Vale a Pena? (Is Local AI Worth It?)

[![Is Local AI Worth It? Do the math before you buy the machine](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-local-vale-a-pena/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You pay for AI every month, and you're thinking about buying a machine to run a model at home and stop paying. This free kit does the math first: it compares buying the machine, using the same open model over the internet, mixing the two with Claude Opus 5.6, and renting a graphics card by the hour. You enter your usage and your store's price, and it tells you whether the purchase pays for itself, how long that takes, and whether the machine can handle the work. The calculator opens in your browser; the full kit needs Python 3.9 or newer. It doesn't download or run any model.

## 📖 User guide

Full guide: **https://inematds.github.io/ia-local-vale-a-pena/guia/en/** · Calculator in the browser: **https://inematds.github.io/ia-local-vale-a-pena/calculadora/?l=en** · Build it from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)**

## Ask your AI to do it with you

```
Read the repository https://github.com/inematds/ia-local-vale-a-pena (README and vale.py).
Explain to me in plain language what it calculates and what it doesn't measure. Don't install anything yet.
After I say yes:
1. Download the kit into a folder of mine and run the tests.
2. Ask me how much AI I use per month, how much of that is repeated text, and which machine I'm thinking of buying.
3. Run vale.py with my numbers and my store's price.
4. Show me the four paths: buy, use the open model over the internet, mix with Opus 5.6, and rent a graphics card by the hour.
5. Tell me which of my tasks can go to the cheap model and how to test the quality first.
6. Give me a recommendation with the reason.
Don't buy, subscribe to, or sign up for anything on my behalf.
```

## How much it costs

The kit and the calculator are free, don't charge per use, and don't call any AI. If your AI installs the kit for you, it uses a little of your plan's quota. The machine and the model usage, if you sign up for them, are paid directly to whoever sells them.

## What's in the kit

This kit helps you decide whether it's worth buying a machine for AI, before you spend the money. To do that, you get:

**A program (`vale.py`) that runs 5 calculations at once:**

| Calculation | What it answers |
|---|---|
| Over the internet | how much your usage costs per month on four models |
| Buying | how long the machine takes to break even, against Opus and against the same model over the internet |
| Can it keep up? | how many hours per month the machine needs to work |
| Mixing | how much it costs if the easy part goes to the cheapest open model over the internet |
| Renting | how much a rented graphics card costs per hour, counting idle hours, and how long until buying breaks even with renting |

**And what comes with it:**

- **[Calculator in the browser](https://inematds.github.io/ia-local-vale-a-pena/calculadora/?l=en)**: the same math, in Portuguese, English, and Spanish.
- **[Price and score table](dados/precos.json)**: four models, five machines, and the hourly rental, with source and date.
- **Two ready-made examples**: `--perfil sozinho` and `--perfil equipe`.
- **[Playbook](PLAYBOOK.en.md)**: the step-by-step for building everything from scratch and updating the numbers.
- **[25 tests](testes/)**: check that the program and the calculator give the same answer.

---

## Technical installation

Only the Python 3.9+ standard library. It doesn't use the internet, doesn't download a model, and doesn't call any AI. Tested on Linux with Python 3.12 (12/24/2026); macOS and Windows were not tested.

```bash
git clone https://github.com/inematds/ia-local-vale-a-pena
cd ia-local-vale-a-pena
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 vale.py --perfil equipe
```

The program's answers in the terminal come out in Portuguese; for English, use the [calculator](https://inematds.github.io/ia-local-vale-a-pena/calculadora/?l=en).

| Option | What it's for |
|---|---|
| `--entrada 15 --saida 5` | millions of tokens sent and received per month |
| `--cache 90` | how much of the input is rereading (cache), in % |
| `--maquina spark` | `spark`, `rtx5090`, `mac36`, `mac512`, or `cluster` |
| `--preco 9000 --watts 600 --kwh 0.2` | the numbers for your machine and your electricity |
| `--facil 80` | share of the work that goes to the cheap model, in % |
| `--aluguel 1.39 --ligada 60` | price of the rented graphics card per hour, in US dollars, and how many hours per month it stays on |
| `--anos 3` | how many years the machine has to pay for itself in |

**How the math decides**, in this order:

1. **can't keep up**: the work needs more than 730 machine hours per month;
2. **buy**: it breaks even within the deadline even against the same model over the internet;
3. **switch models**: it only breaks even against Opus, so the same model over the internet gives you the savings without the purchase;
4. **don't buy**: it doesn't break even, not even against Opus.

Cost per month = input × (new part × price + reread part × cache price) + output × price. Payback time = machine price ÷ (internet bill − electricity).

## The process, from start to finish

1. 🧠 **You** open the calculator or run `python3 vale.py`.
2. 🧠 **You** enter your usage: `python3 vale.py --entrada 15 --saida 5 --cache 50`.
3. 🧠 **You** add the machine: `--maquina rtx5090 --preco 9000`.
4. ⚙️ The program compares the four paths and gives the answer with the reason.
5. 🧠 **You** test the cheap model on the easy tasks before switching.
6. 🧠 If a price or score changed: edit `dados/precos.json` and run ⚙️ `python3 atualizar.py`, which carries the numbers over to the calculator.

## What was checked

On 12/24/2026, without testing machines or models:

- **Claude prices**: [official page](https://platform.claude.com/docs/en/about-claude/pricing). Opus 5.6 at $4 per million sent, $0.20 for rereading, and $20 per million received.
- **DeepSeek prices**: [official page](https://api-docs.deepseek.com/quick_start/pricing), off-peak. At peak it's double.
- **Muse Glimmer 1.5 price and all scores**: [Artificial Analysis](https://artificialanalysis.ai/models), maximum effort for each model. The Glimmer price is the median across hosting providers.
- **Machine prices**: third-party sites, in the United States. [DGX Spark](https://gpuwerk.com/dgx-spark/price/) at $6,950 and [RTX 5090](https://shattered.io/rtx-5090-rent-vs-buy-0-69-hour-vs-6899-99-street-price-dec-19/) starting at around $6,900, card only. The set of four is 4 × $6,950, without cables.
- **Speed**: from third parties. [Four DGX Sparks with DeepSeek](https://www.aidenle.com/recipes/deepseek-v4-1-flash-4x-dgx-spark/): 185 tokens per second adding up 6 simultaneous requests, 2,143 for reading. [RTX 5090 with Glimmer](https://xenospectrum.com/en/meta-muse-glimmer-15-benchmarks/): measured by Meta, we use 250. One DGX Spark with Glimmer: reports of about 12, done with version 1.0.
- **Mac Studio and rental** (12/25/2026): price at the [Apple Store](https://www.apple.com/shop/buy-mac/mac-studio) and, for 512 GB, at [MacRumors](https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/). Speed measured by the community: [23.8 tokens per second on the 36 GB model with Glimmer](https://llmcheck.net/models/muse-glimmer-15-30b-on-m5-max/) and [92 on the 512 GB model with DeepSeek, adding up 2 requests](https://forum.level1techs.com/t/mac-studio-m5-ultra-512-gb-local-ai-benchmark-native-mtp-35-to-79-64k-caching-4-client-serving-powermetrics-telemetry/261515). Maximum power draw on [Apple's page](https://support.apple.com/en-us/102027). A rented RTX 5090 costs $1.39 per hour on [Runpod](https://www.runpod.io/pricing).

**Not included in the math:** the extra cost of writing the cache, the extra attempts a weaker model needs, maintenance, taxes, and the machine's resale value.

## Goes well with

- [custo-por-resultado](https://github.com/inematds/custo-por-resultado): find out how much each of your tasks costs in Claude Code.
- [maestro-roteador](https://github.com/inematds/maestro-roteador): pick the right model for each part of the work.
- [compare-sua-ia-local](https://github.com/inematds/compare-sua-ia-local): measure the answers, time, and memory of local models.
- [ia-no-bolso](https://github.com/inematds/ia-no-bolso): AI without internet on your phone.

A free educational project from [INEMA.CLUB](https://inema.club). License in the `LICENSE` file.
