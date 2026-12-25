# IA Local Vale a Pena?

[![IA Local Vale a Pena? A conta antes de comprar a máquina](guia/assets/banner.jpg)](https://inematds.github.io/ia-local-vale-a-pena/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você paga IA todo mês e pensa em comprar uma máquina para rodar um modelo em casa e parar de pagar. Este kit gratuito faz a conta antes: compara comprar a máquina, usar o mesmo modelo aberto pela internet, misturar os dois com o Claude Opus 5.6 e alugar uma placa por hora. Você põe o seu uso e o preço da sua loja, e ele responde se a compra se paga, em quanto tempo e se a máquina dá conta. A calculadora abre no navegador; o kit completo precisa de Python 3.9 ou mais novo. Ele não baixa nem roda modelo.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/ia-local-vale-a-pena/guia/** · Calculadora no navegador: **https://inematds.github.io/ia-local-vale-a-pena/calculadora/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)**

## Peça para a sua IA fazer com você

```
Leia o repositório https://github.com/inematds/ia-local-vale-a-pena (README e vale.py).
Me explique em linguagem simples o que ele calcula e o que ele não mede. Não instale nada ainda.
Depois do meu sim:
1. Baixe o kit numa pasta minha e rode os testes.
2. Me pergunte quanto eu uso de IA por mês, quanto disso é texto repetido e qual máquina penso em comprar.
3. Rode o vale.py com os meus números e o preço da minha loja.
4. Me mostre os quatro caminhos: comprar, usar o modelo aberto pela internet, misturar com o Opus 5.6 e alugar uma placa por hora.
5. Me diga quais tarefas minhas podem ir para o modelo barato e como testar a qualidade antes.
6. Me dê uma recomendação com o motivo.
Não compre, não assine e não contrate nada por mim.
```

## Quanto custa

O kit e a calculadora são grátis, não cobram por uso e não chamam IA. Se a sua IA instalar o kit para você, ela gasta um pouco da cota do seu plano. A máquina e o uso dos modelos, se você contratar, são pagos direto a quem vende.

## O que vem no kit

Este kit serve para você decidir se vale comprar uma máquina para IA, antes de gastar. Para isso, você recebe:

**Um programa (`vale.py`) que faz 5 contas de uma vez:**

| Conta | O que responde |
|---|---|
| Pela internet | quanto o seu uso custa por mês em quatro modelos |
| Comprando | em quanto tempo a máquina empata, contra o Opus e contra o mesmo modelo pela internet |
| Dá conta? | quantas horas por mês a máquina precisa trabalhar |
| Misturando | quanto fica se a parte fácil for para o modelo aberto mais barato pela internet |
| Alugando | quanto custa uma placa alugada por hora, contando a hora parada, e em quanto tempo a compra empata com o aluguel |

**E o que vem junto:**

- **[Calculadora no navegador](https://inematds.github.io/ia-local-vale-a-pena/calculadora/)**: a mesma conta, em português, inglês e espanhol.
- **[Tabela de preços e notas](dados/precos.json)**: quatro modelos, cinco máquinas e o aluguel por hora, com a fonte e a data.
- **Dois exemplos prontos**: `--perfil sozinho` e `--perfil equipe`.
- **[Playbook](PLAYBOOK.md)**: o passo a passo para montar tudo do zero e atualizar os números.
- **[25 testes](testes/)**: conferem se o programa e a calculadora dão a mesma resposta.

---

## Instalação técnica

Só a biblioteca padrão do Python 3.9+. Não usa a internet, não baixa modelo e não chama IA. Testado em Linux com Python 3.12 (24/12/2026); macOS e Windows não foram testados.

```bash
git clone https://github.com/inematds/ia-local-vale-a-pena
cd ia-local-vale-a-pena
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 vale.py --perfil equipe
```

| Opção | Para quê |
|---|---|
| `--entrada 15 --saida 5` | milhões de tokens enviados e recebidos por mês |
| `--cache 90` | quanto da entrada é releitura (cache), em % |
| `--maquina spark` | `spark`, `rtx5090`, `mac36`, `mac512` ou `cluster` |
| `--preco 9000 --watts 600 --kwh 0.2` | os números da sua máquina e da sua luz |
| `--facil 80` | parte do trabalho que vai para o modelo barato, em % |
| `--aluguel 1.39 --ligada 60` | preço da placa alugada por hora, em US$, e quantas horas por mês ela fica ligada |
| `--anos 3` | em quantos anos a máquina precisa se pagar |

**Como a conta decide**, nesta ordem:

1. **não dá conta**: o trabalho pede mais de 730 horas de máquina por mês;
2. **compre**: empata dentro do prazo até contra o mesmo modelo pela internet;
3. **troque o modelo**: só empata contra o Opus, então o mesmo modelo pela internet dá a economia sem a compra;
4. **não compre**: não empata nem contra o Opus.

Custo por mês = entrada × (parte nova × preço + parte relida × preço do cache) + saída × preço. Prazo = preço da máquina ÷ (conta da internet − luz).

## O processo, do início ao fim

1. 🧠 **Você** abre a calculadora ou roda `python3 vale.py`.
2. 🧠 **Você** informa o uso: `python3 vale.py --entrada 15 --saida 5 --cache 50`.
3. 🧠 **Você** põe a máquina: `--maquina rtx5090 --preco 9000`.
4. ⚙️ O programa compara os quatro caminhos e dá a resposta com o motivo.
5. 🧠 **Você** testa o modelo barato nas tarefas fáceis antes de mudar.
6. 🧠 Mudou preço ou nota: edite `dados/precos.json` e rode ⚙️ `python3 atualizar.py`, que leva os números para a calculadora.

## O que foi conferido

Em 24/12/2026, sem testar máquinas nem modelos:

- **Preços do Claude**: [página oficial](https://platform.claude.com/docs/en/about-claude/pricing). Opus 5.6 a US$ 4 por milhão enviado, US$ 0,20 na releitura e US$ 20 por milhão recebido.
- **Preços do DeepSeek**: [página oficial](https://api-docs.deepseek.com/quick_start/pricing), fora do pico. No pico é o dobro.
- **Preço do Muse Glimmer 1.5 e todas as notas**: [Artificial Analysis](https://artificialanalysis.ai/models), esforço máximo de cada modelo. O preço do Glimmer é a mediana de quem hospeda.
- **Preço das máquinas**: sites de terceiros, nos Estados Unidos. [DGX Spark](https://gpuwerk.com/dgx-spark/price/) a US$ 6.950 e [RTX 5090](https://shattered.io/rtx-5090-rent-vs-buy-0-69-hour-vs-6899-99-street-price-dec-19/) a partir de uns US$ 6.900, só a placa. O conjunto de quatro é 4 × US$ 6.950, sem cabos.
- **Velocidade**: de terceiros. [Quatro DGX Spark com o DeepSeek](https://www.aidenle.com/recipes/deepseek-v4-1-flash-4x-dgx-spark/): 185 tokens por segundo somando 6 pedidos juntos, 2.143 de leitura. [RTX 5090 com o Glimmer](https://xenospectrum.com/en/meta-muse-glimmer-15-benchmarks/): medida pela Meta, usamos 250. Um DGX Spark com o Glimmer: relatos de cerca de 12, feitos com a versão 1.0.
- **Mac Studio e aluguel** (25/12/2026): preço na [loja da Apple](https://www.apple.com/shop/buy-mac/mac-studio) e, para 512 GB, no [MacRumors](https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/). Velocidade medida pela comunidade: [23,8 tokens por segundo no de 36 GB com o Glimmer](https://llmcheck.net/models/muse-glimmer-15-30b-on-m5-max/) e [92 no de 512 GB com o DeepSeek, somando 2 pedidos](https://forum.level1techs.com/t/mac-studio-m5-ultra-512-gb-local-ai-benchmark-native-mtp-35-to-79-64k-caching-4-client-serving-powermetrics-telemetry/261515). Consumo máximo na [página da Apple](https://support.apple.com/en-us/102027). A RTX 5090 alugada custa US$ 1,39 por hora na [Runpod](https://www.runpod.io/pricing).

**Fora da conta:** o custo extra de gravar o cache, as tentativas a mais de um modelo mais fraco, a manutenção, impostos e a revenda da máquina.

## Combina com

- [custo-por-resultado](https://github.com/inematds/custo-por-resultado): descobrir quanto cada tarefa sua gasta no Claude Code.
- [maestro-roteador](https://github.com/inematds/maestro-roteador): escolher o modelo certo para cada parte do trabalho.
- [compare-sua-ia-local](https://github.com/inematds/compare-sua-ia-local): medir resposta, tempo e memória de modelos locais.
- [ia-no-bolso](https://github.com/inematds/ia-no-bolso): IA sem internet no celular.

Projeto educacional e gratuito do [INEMA.CLUB](https://inema.club). Licença no arquivo `LICENSE`.
