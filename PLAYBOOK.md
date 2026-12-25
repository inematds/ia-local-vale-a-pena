# Playbook: IA Local Vale a Pena?, da pasta vazia ao kit funcionando

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

O que você constrói: uma calculadora que diz se uma máquina para IA se paga, contra o modelo caro e contra o mesmo modelo aberto pela internet.

## 1. A pasta

```
meu-kit/
├── dados/precos.json       preços, notas e máquinas, com fonte e data
├── vale.py                 a conta e o comando
├── atualizar.py            leva os dados para a página
├── calculadora/index.html  a mesma conta no navegador
└── testes/teste_vale.py
```

```bash
mkdir -p meu-kit/{dados,calculadora,testes} && cd meu-kit && git init
```

## 2. Os números, antes do código

| Campo | Onde achar |
|---|---|
| `entrada`, `cache`, `saida` | página oficial de preços de cada modelo, por milhão de tokens |
| `nota` | um índice independente, sempre a mesma versão e o mesmo esforço |
| `preco`, `watts` | loja e ficha técnica da máquina |
| `le`, `escreve` | tokens por segundo medidos, com a quantidade de pedidos juntos |

Regra: velocidade não publicada fica `null`, e o programa avisa que a conta está otimista.

**Pedido para a sua IA:**

```
Abra as páginas oficiais de preço dos modelos que eu citar e monte dados/precos.json com entrada, cache, saida, nota e fonte.
Diga a data da leitura. Se um número não estiver na página, use null e me avise. Não estime.
```

## 3. A conta

```
custo do mês = entrada × ((1 − cache) × preço + cache × preço do cache) + saída × preço
horas do mês = saída ÷ velocidade de escrita + entrada nova ÷ velocidade de leitura
prazo        = preço da máquina ÷ (conta da internet − luz)
```

Calcule o prazo duas vezes: contra o modelo caro e contra o mesmo modelo aberto pela internet. A segunda é a que falta na maioria das comparações.

```
horas > 730                                  → não dá conta
prazo contra o aberto ≤ 3 anos               → compre
só o prazo contra o caro ≤ 3 anos            → troque o modelo
nenhum dos dois                              → não compre
```

**Pedido:**

```
Escreva vale.py só com a biblioteca padrão, com as funções custo, horas, luz, meses, misto, aluguel e veredito separadas do comando.
Aceite --perfil, --entrada, --saida, --cache, --maquina, --preco, --watts, --kwh, --facil, --aluguel, --ligada e --anos. Recuse número negativo.
```

## 4. A página

Copie as funções para o JavaScript, entre `/*CONTA*/` e `/*FIM*/`, e deixe os dados num bloco JSON. `python3 atualizar.py` sincroniza os dois.

## 5. Testes

```bash
python3 -m unittest discover -s testes -p 'teste_*.py'
```

Casos que não podem faltar: a conta anual da equipe dá US$ 48.000; a luz maior que a conta nunca empata; cada uma das quatro respostas aparece; página e programa dão o mesmo resultado em 60 combinações.

## 6. Preço novo

1. Edite `dados/precos.json` (números e `conferido_em`).
2. Rode `python3 atualizar.py` e os testes; troque os valores esperados que mudaram.
3. Releia os textos com número: guia, README e a nota da calculadora.

Não precisa de agendamento: rode quando sair modelo ou preço novo.

```
página de preços → dados/precos.json → vale.py ─┐
                                   └→ atualizar.py → calculadora → decisão sua
```
