# Currency Converter Pro

Conversor de monedas en tiempo real con tasas de API publica, cache local y soporte para 150+ monedas.

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB.svg?style=flat&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-16%20passed-brightgreen.svg)](tests/)

---

## Descripcion

**Problema que resuelve:** Necesitas convertir monedas rapidamente sin abrir un navegador, sin publicidad, y sin que te rastreen.

**Como lo resuelve:** Consulta tasas de cambio desde APIs publicas gratuitas (sin API key), cachea resultados localmente por 1 hora, y funciona offline con la ultima tasa conocida. Incluye dos APIs con fallback automatico.

**Para quién es:** Viajeros, freelancers, traders, desarrolladores que necesitan integrar conversion de monedas, y cualquier persona que necesite tasas de cambio actualizadas.

---

## Demo

```
  CURRENCY CONVERTER PRO v1.0.0
  Patricio Tirado - Hyperium IA

  +--------- Conversion ---------+
  |                              |
  |  100.00 USD  =  85.0000 EUR  |
  |                              |
  +------------------------------+

  Rate  1 USD = 0.85 EUR
  From  US Dollar
  To    Euro
```

---

## Instalacion

```bash
git clone https://github.com/hyperiumia/currency-converter.git
cd currency-converter
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Uso

### Convertir monedas

```bash
python main.py convert 100 USD EUR
python main.py convert 5000 CLP USD
python main.py convert 1500 MXN BRL
python main.py convert 0.5 BTC USD
```

### Ver tasas de cambio

```bash
python main.py rates USD
python main.py rates EUR --top 10
python main.py rates CLP
```

### Listar monedas disponibles

```bash
python main.py list
python main.py list --search dollar
python main.py list --search peso
```

### Forzar actualizacion

```bash
python main.py convert 100 USD EUR --refresh
```

---

## Monedas populares soportadas

| Codigo | Moneda | Region |
|--------|--------|--------|
| USD | US Dollar | Norteamerica |
| EUR | Euro | Europa |
| GBP | British Pound | Europa |
| JPY | Japanese Yen | Asia |
| CLP | Chilean Peso | Sudamerica |
| MXN | Mexican Peso | Norteamerica |
| BRL | Brazilian Real | Sudamerica |
| COP | Colombian Peso | Sudamerica |
| PEN | Peruvian Sol | Sudamerica |
| ARS | Argentine Peso | Sudamerica |
| CNY | Chinese Yuan | Asia |
| KRW | South Korean Won | Asia |
| INR | Indian Rupee | Asia |

+ 130 monedas mas disponibles via API.

---

## Decisiones Tecnicas

| Decision | Alternativas | Eleccion | Razon |
|----------|-------------|----------|-------|
| API primaria | exchangerate-api, frankfurter, open.er-api | exchangerate-api | 150+ monedas, sin API key |
| API fallback | Ninguna, open.er-api | open.er-api | Sin limite de requests |
| Cache | Sin cache, Redis, archivo JSON | Archivo JSON | Simple, sin dependencias extra |
| CLI | argparse, click | argparse | Modulo estandar |
| Terminal | print, rich | rich | Tablas y paneles |

Ver `docs/adr/001-api-choice.md` para analisis detallado.

---

## Estructura del Proyecto

```
currency-converter/
  main.py            # Punto de entrada
  src/
    api.py           # Cliente API con cache y fallback
    cli.py           # Interfaz CLI
    config.py        # Constantes, monedas, nombres
  tests/
    test_api.py      # 10 tests del API client
    test_cli.py      # 6 tests del CLI
  docs/adr/
    001-api-choice.md
  README.md
  requirements.txt
  .gitignore
  LICENSE
```

---

## Tests

```bash
pytest tests/ -v
```

---

## Stack

Python 3.12 | requests | rich | argparse | pytest

---

## Posibles Mejoras

- Grafico historico de tasas (matplotlib)
- Modo interactivo con seleccion de monedas
- Alertas de tasa: notificar cuando una moneda alcanza un valor
- Soporte de criptomonedas (CoinGecko API)
- GUI con CustomTkinter
- Plugin de calculadora: expresiones como '100 USD + 50 EUR in CLP'

---

## Licencia

MIT License

---

## Autor

**Patricio Tirado** - [Hyperium IA](https://www.hyperiumia.com)

[![GitHub](https://img.shields.io/badge/GitHub-hyperiumia-black.svg?style=flat&logo=github)](https://github.com/hyperiumia)
[![Website](https://img.shields.io/badge/Web-hyperiumia.com-FF6B00.svg?style=flat&logo=google-chrome&logoColor=white)](https://www.hyperiumia.com)