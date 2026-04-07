import numpy as np
from scipy.optimize import linprog


def construir_restricciones(precios, presupuesto, porcentaje_max, porcentaje_min):
    """
    Arma las matrices de restricciones para el problema de PL.

    Restricciones de igualdad (A_eq · x = b_eq):
        La inversión total debe ser exactamente igual al presupuesto.

    Restricciones de desigualdad (A_ub · x ≤ b_ub):
        Cada activo no puede superar su porcentaje máximo.

    Bounds:
        Cada activo debe tener al menos el porcentaje mínimo asignado.
    """
    n = len(precios)

    # Igualdad: sum(precio_i * x_i) = presupuesto
    A_eq = [precios]
    b_eq = [presupuesto]

    # Desigualdad: x_i ≤ max_i  (expresado en unidades de activo)
    A_ub = np.eye(n).tolist()
    b_ub = [
        (porcentaje_max[i] * presupuesto) / (precios[i] * 100)
        for i in range(n)
    ]

    # Mínimos por activo (lower bound de cada variable)
    mins = [
        (porcentaje_min[i] * presupuesto) / (precios[i] * 100)
        for i in range(n)
    ]
    bounds = [(m, None) for m in mins]

    return A_eq, b_eq, A_ub, b_ub, bounds


def resolver_lp(precios, presupuesto, porcentaje_max, porcentaje_min):
    """
    Resuelve el problema de programación lineal (maximización uniforme).
    Devuelve un dict con cantidades, inversiones y porcentajes por activo,
    o None si no se encontró solución factible.
    """
    n = len(precios)

    # Función objetivo: maximizar la inversión total (equivale a c = [-1, ..., -1])
    c = [-1] * n

    A_eq, b_eq, A_ub, b_ub, bounds = construir_restricciones(
        precios, presupuesto, porcentaje_max, porcentaje_min
    )

    res = linprog(c, A_eq=A_eq, b_eq=b_eq, A_ub=A_ub, b_ub=b_ub,
                  bounds=bounds, method="highs")

    if not res.success:
        return None, res.message

    cantidades  = res.x
    inversiones = [cantidades[i] * precios[i] for i in range(n)]
    porcentajes = [(inv / presupuesto) * 100 for inv in inversiones]

    return {
        "cantidades":  cantidades,
        "inversiones": inversiones,
        "porcentajes": porcentajes,
        "objetivo":    -res.fun,   # revertimos el signo de maximización
    }, None
