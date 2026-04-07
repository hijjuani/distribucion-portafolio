from config import TICKERS, PRESUPUESTO, PORCENTAJE_MAX, PORCENTAJE_MIN
from data_loader import obtener_precios
from optimizer import resolver_lp
from visualization import plot_portafolio


def main():
    print("─" * 35)
    print("    Optimizador de Portafolio")
    print("        Método Simplex")
    print("─" * 35)

    # 1. Obtener precios actuales
    print("\n📡 Descargando precios de mercado...")
    precios = obtener_precios(TICKERS)
    for t, p in zip(TICKERS, precios):
        print(f"   {t:<8} $ {p:,.2f}")

    # 2. Resolver el problema de PL
    print("\n⚙️  Resolviendo...")
    resultado, error = resolver_lp(precios, PRESUPUESTO, PORCENTAJE_MAX, PORCENTAJE_MIN)

    if resultado is None:
        print(f"\n❌ No se encontró solución: {error}")
        return

    # 3. Mostrar resultados en consola
    print("\n✅ Solución encontrada:")
    print(f"{'Ticker':<8} {'Unidades':>10} {'Inversión':>14} {'%':>8}")
    print("─" * 44)
    for i, t in enumerate(TICKERS):
        print(
            f"{t:<8} {resultado['cantidades'][i]:>10.4f}"
            f" $ {resultado['inversiones'][i]:>12,.2f}"
            f" {resultado['porcentajes'][i]:>7.2f}%"
        )
    print("─" * 44)
    print(f"{'TOTAL':<8} {'':>10} $ {sum(resultado['inversiones']):>12,.2f}  100.00%")

    # 4. Visualizar
    plot_portafolio(TICKERS, resultado["porcentajes"])


if __name__ == "__main__":
    main()
