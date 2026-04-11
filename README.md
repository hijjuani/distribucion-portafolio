# 📐 Optimizador de Portafolio – Método Simplex

Problema: asignar el porcentaje óptimo de cada activo en un portafolio de una manera fácil y rápida.

El programa distribuye un presupuesto de inversión entre un conjunto de activos financieros aplicando **Programación Lineal (Método Simplex)**, respetando porcentajes mínimos y máximos definidos por el usuario. Los precios se obtienen en tiempo real desde Yahoo Finance.

---

## 📊 ¿Qué hace este proyecto?

1. Descarga el precio de mercado actual de cada activo via `yfinance`.
2. Formula un problema de **Programación Lineal** con las restricciones de presupuesto y pesos.
3. Resuelve el problema usando el solver **HiGHS** via `scipy.optimize.linprog`.
4. Imprime en consola la distribución óptima (unidades, inversión y porcentaje por activo).
5. Genera un gráfico de torta con la composición del portafolio.

---

## 🧠 Teoría: Programación Lineal y Método Simplex

### ¿Qué es la Programación Lineal?

La **Programación Lineal (PL)** es una técnica de optimización matemática que busca maximizar o minimizar una función objetivo lineal sujeta a un conjunto de restricciones lineales (igualdades o desigualdades).

Forma estándar:

```
Minimizar:    cᵀ · x
Sujeto a:     A_eq · x  =  b_eq     (restricciones de igualdad)
              A_ub · x  ≤  b_ub     (restricciones de desigualdad)
              lb ≤ x ≤ ub           (cotas por variable)
```

### Formulación del problema de portafolio

Sea `xᵢ` la cantidad de unidades a comprar del activo `i`, `pᵢ` su precio, y `B` el presupuesto total:

**Función objetivo** (maximizar la inversión total):
```
Maximizar:  Σ xᵢ
```

**Restricción de presupuesto** (igualdad):
```
Σ pᵢ · xᵢ = B
```

**Restricciones de peso máximo** (desigualdad):
```
xᵢ ≤ (max_i% · B) / (pᵢ · 100)    ∀ i
```

**Cotas inferiores** (peso mínimo garantizado):
```
xᵢ ≥ (min_i% · B) / (pᵢ · 100)    ∀ i
```

### El Método Simplex

El **Método Simplex** (Dantzig, 1947) resuelve problemas de PL recorriendo los vértices del poliedro factible (región definida por las restricciones) en busca del óptimo. Cada iteración se mueve a un vértice adyacente que mejora el valor de la función objetivo.

Este proyecto usa el solver **HiGHS**, una implementación moderna del Simplex revisado con técnicas de punto interior, incluido en `scipy >= 1.7`.

### Interpretación del resultado

El solver devuelve la asignación `x*` que maximiza la inversión total respetando todas las restricciones. Si no existe solución factible (las restricciones son incompatibles), se reporta el error correspondiente.

---

## 🗂️ Estructura del proyecto

```
portfolio-optimizer/
│
├── config.py           # Parámetros del problema (tickers, presupuesto, pesos)
├── data_loader.py      # Descarga de precios desde Yahoo Finance
├── optimizer.py        # Formulación y resolución del problema de PL
├── visualization.py    # Gráfico de torta del portafolio óptimo
├── main.py             # Punto de entrada
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalación

```bash
pip install -r requirements.txt
```

---

## ▶️ Uso

### 1. Configurar el problema en `config.py`

```python
PRESUPUESTO = 1_000_000        # Monto total a invertir

TICKERS = ["AAPL", "GOOGL", "NVDA", ...]

PORCENTAJE_MAX = [20, 30, 40, ...]   # Máximo % por activo
PORCENTAJE_MIN = [ 5, 10,  0, ...]   # Mínimo % por activo
```

### 2. Ejecutar

```bash
python main.py
```

### Ejemplo de output en consola

```
─────────────────────────────────────
    Optimizador de Portafolio
        Método Simplex
─────────────────────────────────────

📡 Descargando precios de mercado...
   AAPL     $  189.30
   GOOGL    $  175.80
   ...

✅ Solución encontrada:
Ticker    Unidades      Inversión        %
────────────────────────────────────────────
AAPL        52.8200  $    9,999.73   1.00%
GOOGL       56.8800  $   10,000.22   1.00%
...
```

---

## 📚 Referencias

- Dantzig, G. B. (1963). *Linear Programming and Extensions.* Princeton University Press.
- Huangfu, Q. & Hall, J. A. J. (2018). *Parallelizing the dual revised simplex method.* Mathematical Programming Computation.
- [SciPy – linprog documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html)
- [HiGHS Solver](https://highs.dev/)

---

## 📝 Licencia

MIT License. Libre para usar, modificar y distribuir.
