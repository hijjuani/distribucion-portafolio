import matplotlib.pyplot as plt


def plot_portafolio(tickers: list[str], porcentajes: list[float]) -> None:
    """
    Genera un gráfico de torta con la distribución óptima del portafolio.
    Solo muestra activos con asignación mayor a cero.
    """
    activos = [
        (tickers[i], porcentajes[i])
        for i in range(len(porcentajes))
        if porcentajes[i] > 0
    ]

    if not activos:
        print("No hay activos con inversión para graficar.")
        return

    labels, values = zip(*activos)

    colors  = plt.cm.tab10.colors
    explode = [0.05] * len(values)

    plt.figure(figsize=(8, 8))
    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        explode=explode,
        shadow=True,
    )
    plt.title("Distribución óptima del portafolio (%)", fontsize=14)
    plt.tight_layout()
    plt.show()
