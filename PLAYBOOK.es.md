# Playbook: ¿Vale la pena la IA local?, de la carpeta vacía al kit funcionando

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

Lo que construyes: una calculadora que dice si una máquina para IA se paga sola, frente al modelo caro y frente al mismo modelo abierto por internet.

## 1. La carpeta

```
meu-kit/
├── dados/precos.json       precios, notas y máquinas, con fuente y fecha
├── vale.py                 la cuenta y el comando
├── atualizar.py            lleva los datos a la página
├── calculadora/index.html  la misma cuenta en el navegador
└── testes/teste_vale.py
```

```bash
mkdir -p meu-kit/{dados,calculadora,testes} && cd meu-kit && git init
```

## 2. Los números, antes del código

| Campo | Dónde encontrarlo |
|---|---|
| `entrada`, `cache`, `saida` | página oficial de precios de cada modelo, por millón de tokens |
| `nota` | un índice independiente, siempre la misma versión y el mismo esfuerzo |
| `preco`, `watts` | tienda y ficha técnica de la máquina |
| `le`, `escreve` | tokens por segundo medidos, con la cantidad de pedidos simultáneos |

Regla: la velocidad no publicada queda en `null`, y el programa avisa que la cuenta es optimista.

**Pedido para tu IA:**

```
Abre las páginas oficiales de precios de los modelos que yo mencione y arma dados/precos.json con entrada, cache, saida, nota y fonte.
Di la fecha de la lectura. Si un número no está en la página, usa null y avísame. No estimes.
```

## 3. La cuenta

```
costo del mes = entrada × ((1 − caché) × precio + caché × precio del caché) + salida × precio
horas del mes = salida ÷ velocidad de escritura + entrada nueva ÷ velocidad de lectura
plazo         = precio de la máquina ÷ (cuenta de internet − luz)
```

Calcula el plazo dos veces: frente al modelo caro y frente al mismo modelo abierto por internet. La segunda es la que falta en la mayoría de las comparaciones.

```
horas > 730                                  → no da abasto
plazo frente al abierto ≤ 3 años             → compra
solo el plazo frente al caro ≤ 3 años        → cambia de modelo
ninguno de los dos                           → no compres
```

**Pedido:**

```
Escribe vale.py solo con la biblioteca estándar, con las funciones custo, horas, luz, meses, misto, aluguel y veredito separadas del comando.
Acepta --perfil, --entrada, --saida, --cache, --maquina, --preco, --watts, --kwh, --facil, --aluguel, --ligada y --anos. Rechaza números negativos.
```

## 4. La página

Copia las funciones al JavaScript, entre `/*CONTA*/` y `/*FIM*/`, y deja los datos en un bloque JSON. `python3 atualizar.py` sincroniza los dos.

## 5. Pruebas

```bash
python3 -m unittest discover -s testes -p 'teste_*.py'
```

Casos que no pueden faltar: la cuenta anual del equipo da US$ 48.000; si la luz cuesta más que la cuenta, nunca se recupera la inversión; aparece cada una de las cuatro respuestas; la página y el programa dan el mismo resultado en 60 combinaciones.

## 6. Precio nuevo

1. Edita `dados/precos.json` (números y `conferido_em`).
2. Ejecuta `python3 atualizar.py` y las pruebas; cambia los valores esperados que hayan cambiado.
3. Relee los textos con números: guía, README y la nota de la calculadora.

No hace falta programarlo: ejecútalo cuando salga un modelo o un precio nuevo.

```
página de precios → dados/precos.json → vale.py ─┐
                                    └→ atualizar.py → calculadora → decisión tuya
```
