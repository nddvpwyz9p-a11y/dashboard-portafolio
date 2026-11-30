# =====================================================================
#  mi_portafolio.py  ·  LA FICHA DE TU PORTAFOLIO
#  Copia aquí los valores de la sección 1 del taller y tus respuestas
#  de la sección 13. La app (app.py) lee este archivo: no necesitas
#  tocar app.py para que el dashboard muestre TU portafolio.
# =====================================================================

# ---------- 1. Identificación ----------------------------------------
nombre_portafolio = "Portafolio Equilibrio Global"
integrantes = "Nombre 1 · Nombre 2 · Nombre 3"

# ---------- 2. Composición (igual que en el taller) -------------------
activos = ["AAPL", "MSFT", "JPM", "XOM", "JNJ", "NVDA"]

info_activos = {
    "AAPL": ("Apple", "Tecnología"),
    "MSFT": ("Microsoft", "Tecnología"),
    "JPM":  ("JPMorgan Chase", "Financiero"),
    "XOM":  ("ExxonMobil", "Energía"),
    "JNJ":  ("Johnson & Johnson", "Salud"),
    "NVDA": ("NVIDIA", "Tecnología"),
}

# Pesos en el MISMO orden de `activos`. Deben sumar 1.
pesos = [0.15, 0.15, 0.20, 0.15, 0.20, 0.15]

benchmark = "SPY"
fecha_inicio = "2023-01-01"
fecha_fin = "2026-01-01"
monto_inicial = 10_000
tasa_libre_riesgo = 0.04      # anual

# ---------- 3. Mensaje para el inversionista (sección 13 del taller) --
justificacion = (
    "Escribe aquí, en dos o tres líneas, por qué elegiste estos activos y estos pesos."
)

resumen_ejecutivo = (
    "Escribe aquí tu resumen ejecutivo (máximo 5 líneas): qué es el portafolio, "
    "cómo le fue frente al benchmark y cuál es su perfil de riesgo."
)

hallazgos = [
    "Rendimiento: ...",
    "Riesgo y diversificación: ...",
    "Eventos extremos: ...",
]

riesgos = "Principales riesgos: concentración, correlaciones altas, colas pesadas..."

limitaciones = (
    "Limitaciones: período analizado, rendimientos pasados frente a futuros, "
    "supuesto de normalidad, rebalanceo diario, costos de transacción..."
)

perfil_inversionista = "Moderado"   # Conservador, Moderado o Agresivo
