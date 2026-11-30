# Portafolio Equilibrio Global

Dashboard para inversionistas construido con Python y Streamlit.

**Curso:** Lenguajes de Programación · Ingeniería Financiera · ITM

**Integrantes:** Nombre 1 · Nombre 2 · Nombre 3

## Portafolio

- Activos: AAPL, MSFT, JPM, XOM, JNJ, NVDA
- Benchmark: SPY
- Período: 2023-01-01 a 2026-01-01
- Monto inicial: USD 10,000

## Ejecución local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Fuente de datos

Yahoo Finance mediante yfinance. Si la descarga falla,
la aplicación utiliza precios_respaldo.csv como respaldo.

## Nota legal

Rendimientos pasados no garantizan rendimientos futuros.
Este proyecto tiene fines académicos y no constituye
una recomendación de inversión.
