# ─────────────────────────────────────────────
#  Configuración del problema de optimización
# ─────────────────────────────────────────────

# Presupuesto total a invertir (en la moneda del mercado)
PRESUPUESTO = 1_000_000

# Tickers de los activos
TICKERS = [
    "AAPL", "GOOGL", "TSLA", "AMZN", "^SPX",
    "BTC",  "KO",    "DIS",  "NVDA", "INTC"
]

# Porcentaje máximo permitido por activo (suma puede superar 100%)
PORCENTAJE_MAX = [10, 15, 20, 30, 20, 15, 25, 50, 40, 10]

# Porcentaje mínimo obligatorio por activo (puede ser 0)
PORCENTAJE_MIN = [ 0,  5,  0, 15,  5, 10,  5, 10, 30,  5]
