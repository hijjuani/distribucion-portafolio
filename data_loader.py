import yfinance as yf


def obtener_precios(tickers: list[str]) -> list[float]:
    """
    Obtiene el precio de mercado actual para cada ticker.
    Lanza un ValueError si no puede obtener el precio de algún activo.
    """
    precios = []
    for t in tickers:
        info = yf.Ticker(t).info
        precio = info.get("regularMarketPrice") or info.get("previousClose")
        if precio is None:
            raise ValueError(f"No se pudo obtener el precio de '{t}'.")
        precios.append(precio)
    return precios
