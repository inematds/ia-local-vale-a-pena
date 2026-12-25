# IA Local Vale a Pena? (¿Vale la pena la IA local?)

[![IA Local Vale a Pena? Las cuentas antes de comprar la máquina](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-local-vale-a-pena/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Pagas IA todos los meses y piensas en comprar una máquina para correr un modelo en casa y dejar de pagar. Este kit gratuito hace las cuentas antes: compara comprar la máquina, usar el mismo modelo abierto por internet, mezclar los dos con Claude Opus 5.6 y alquilar una tarjeta gráfica por hora. Pones tu uso y el precio de tu tienda, y te responde si la compra se paga, en cuánto tiempo y si la máquina da abasto. La calculadora se abre en el navegador; el kit completo necesita Python 3.9 o más nuevo. No descarga ni corre ningún modelo.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/ia-local-vale-a-pena/guia/es/** · Calculadora en el navegador: **https://inematds.github.io/ia-local-vale-a-pena/calculadora/?l=es** · Construir desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/inematds/ia-local-vale-a-pena (README y vale.py).
Explícame en lenguaje simple qué calcula y qué no mide. No instales nada todavía.
Después de mi sí:
1. Descarga el kit en una carpeta mía y corre las pruebas.
2. Pregúntame cuánto uso de IA por mes, cuánto de eso es texto repetido y qué máquina pienso comprar.
3. Corre vale.py con mis números y el precio de mi tienda.
4. Muéstrame los cuatro caminos: comprar, usar el modelo abierto por internet, mezclar con el Opus 5.6 y alquilar una tarjeta por hora.
5. Dime cuáles de mis tareas pueden ir al modelo barato y cómo probar la calidad antes.
6. Dame una recomendación con el motivo.
No compres, no te suscribas y no contrates nada por mí.
```

## Cuánto cuesta

El kit y la calculadora son gratis, no cobran por uso y no llaman a ninguna IA. Si tu IA instala el kit por ti, gasta un poco de la cuota de tu plan. La máquina y el uso de los modelos, si los contratas, se pagan directo a quien los vende.

## Qué incluye el kit

Este kit sirve para que decidas si vale la pena comprar una máquina para IA, antes de gastar. Para eso, recibes:

**Un programa (`vale.py`) que hace 5 cuentas de una vez:**

| Cuenta | Qué responde |
|---|---|
| Por internet | cuánto cuesta tu uso por mes en cuatro modelos |
| Comprando | en cuánto tiempo la máquina se paga, frente a Opus y frente al mismo modelo por internet |
| ¿Da abasto? | cuántas horas por mes necesita trabajar la máquina |
| Mezclando | cuánto sale si la parte fácil va al modelo abierto más barato por internet |
| Alquilando | cuánto cuesta una tarjeta alquilada por hora, contando la hora inactiva, y en cuánto tiempo la compra empata con el alquiler |

**Y lo que viene junto:**

- **[Calculadora en el navegador](https://inematds.github.io/ia-local-vale-a-pena/calculadora/?l=es)**: la misma cuenta, en portugués, inglés y español.
- **[Tabla de precios y puntajes](dados/precos.json)**: cuatro modelos, cinco máquinas y el alquiler por hora, con la fuente y la fecha.
- **Dos ejemplos listos**: `--perfil sozinho` y `--perfil equipe`.
- **[Playbook](PLAYBOOK.es.md)**: el paso a paso para armar todo desde cero y actualizar los números.
- **[25 pruebas](testes/)**: verifican que el programa y la calculadora den la misma respuesta.

---

## Instalación técnica

Solo la biblioteca estándar de Python 3.9+. No usa internet, no descarga modelos y no llama a ninguna IA. Probado en Linux con Python 3.12 (24/12/2026); macOS y Windows no fueron probados.

```bash
git clone https://github.com/inematds/ia-local-vale-a-pena
cd ia-local-vale-a-pena
python3 -m unittest discover -s testes -p 'teste_*.py'
python3 vale.py --perfil equipe
```

Las respuestas del programa en la terminal salen en portugués; para verlas en español, usa la [calculadora](https://inematds.github.io/ia-local-vale-a-pena/calculadora/?l=es).

| Opción | Para qué |
|---|---|
| `--entrada 15 --saida 5` | millones de tokens enviados y recibidos por mes |
| `--cache 90` | cuánto de la entrada es relectura (caché), en % |
| `--maquina spark` | `spark`, `rtx5090`, `mac36`, `mac512` o `cluster` |
| `--preco 9000 --watts 600 --kwh 0.2` | los números de tu máquina y de tu luz |
| `--facil 80` | parte del trabajo que va al modelo barato, en % |
| `--aluguel 1.39 --ligada 60` | precio de la tarjeta alquilada por hora, en US$, y cuántas horas al mes está encendida |
| `--anos 3` | en cuántos años la máquina tiene que pagarse |

**Cómo decide la cuenta**, en este orden:

1. **no da abasto**: el trabajo pide más de 730 horas de máquina por mes;
2. **compra**: se paga dentro del plazo incluso frente al mismo modelo por internet;
3. **cambia de modelo**: solo se paga frente a Opus, así que el mismo modelo por internet te da el ahorro sin la compra;
4. **no compres**: no se paga ni siquiera frente a Opus.

Costo por mes = entrada × (parte nueva × precio + parte releída × precio del caché) + salida × precio. Plazo = precio de la máquina ÷ (cuenta de internet − luz).

## El proceso, de principio a fin

1. 🧠 **Tú** abres la calculadora o corres `python3 vale.py`.
2. 🧠 **Tú** indicas el uso: `python3 vale.py --entrada 15 --saida 5 --cache 50`.
3. 🧠 **Tú** pones la máquina: `--maquina rtx5090 --preco 9000`.
4. ⚙️ El programa compara los cuatro caminos y da la respuesta con el motivo.
5. 🧠 **Tú** pruebas el modelo barato en las tareas fáciles antes de cambiar.
6. 🧠 Si cambió un precio o un puntaje: edita `dados/precos.json` y corre ⚙️ `python3 atualizar.py`, que lleva los números a la calculadora.

## Qué se verificó

El 24/12/2026, sin probar máquinas ni modelos:

- **Precios de Claude**: [página oficial](https://platform.claude.com/docs/en/about-claude/pricing). Opus 5.6 a US$ 4 por millón enviado, US$ 0,20 en la relectura y US$ 20 por millón recibido.
- **Precios de DeepSeek**: [página oficial](https://api-docs.deepseek.com/quick_start/pricing), fuera de la hora pico. En hora pico es el doble.
- **Precio de Muse Glimmer 1.5 y todos los puntajes**: [Artificial Analysis](https://artificialanalysis.ai/models), esfuerzo máximo de cada modelo. El precio de Glimmer es la mediana de quienes lo hospedan.
- **Precio de las máquinas**: sitios de terceros, en Estados Unidos. [DGX Spark](https://gpuwerk.com/dgx-spark/price/) a US$ 6.950 y [RTX 5090](https://shattered.io/rtx-5090-rent-vs-buy-0-69-hour-vs-6899-99-street-price-dec-19/) desde unos US$ 6.900, solo la tarjeta. El conjunto de cuatro es 4 × US$ 6.950, sin cables.
- **Velocidad**: de terceros. [Cuatro DGX Spark con DeepSeek](https://www.aidenle.com/recipes/deepseek-v4-1-flash-4x-dgx-spark/): 185 tokens por segundo sumando 6 pedidos a la vez, 2.143 de lectura. [RTX 5090 con Glimmer](https://xenospectrum.com/en/meta-muse-glimmer-15-benchmarks/): medida por Meta, usamos 250. Un DGX Spark con Glimmer: reportes de cerca de 12, hechos con la versión 1.0.
- **Mac Studio y alquiler** (25/12/2026): precio en la [tienda de Apple](https://www.apple.com/shop/buy-mac/mac-studio) y, para 512 GB, en [MacRumors](https://macrumors.com/2026/10/28/mac-studio-m5-ultra-512gb-ram/). Velocidad medida por la comunidad: [23,8 tokens por segundo en el de 36 GB con el Glimmer](https://llmcheck.net/models/muse-glimmer-15-30b-on-m5-max/) y [92 en el de 512 GB con el DeepSeek, sumando 2 solicitudes](https://forum.level1techs.com/t/mac-studio-m5-ultra-512-gb-local-ai-benchmark-native-mtp-35-to-79-64k-caching-4-client-serving-powermetrics-telemetry/261515). Consumo máximo en la [página de Apple](https://support.apple.com/en-us/102027). La RTX 5090 alquilada cuesta US$ 1,39 por hora en [Runpod](https://www.runpod.io/pricing).

**Fuera de la cuenta:** el costo extra de grabar el caché, los intentos de más de un modelo más débil, el mantenimiento, los impuestos y la reventa de la máquina.

## Combina con

- [custo-por-resultado](https://github.com/inematds/custo-por-resultado): descubrir cuánto gasta cada tarea tuya en Claude Code.
- [maestro-roteador](https://github.com/inematds/maestro-roteador): elegir el modelo correcto para cada parte del trabajo.
- [compare-sua-ia-local](https://github.com/inematds/compare-sua-ia-local): medir respuesta, tiempo y memoria de modelos locales.
- [ia-no-bolso](https://github.com/inematds/ia-no-bolso): IA sin internet en el celular.

Proyecto educativo y gratuito de [INEMA.CLUB](https://inema.club). Licencia en el archivo `LICENSE`.
