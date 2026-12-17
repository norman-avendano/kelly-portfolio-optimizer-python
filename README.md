# Kelly Portfolio Optimizer (Python)

[![CI - Lint & Pytest](https://github.com/norman-avendano/kelly-portfolio-optimizer-python/actions/workflows/ci.yml/badge.svg)](https://github.com/norman-avendano/kelly-portfolio-optimizer-python/actions)

> **Motor cuantitativo en Python** que implementa el **Criterio de Kelly** (completo y fraccional) con control de riesgo máximo por activo y normalización de portafolio sobre datos sintéticos reproducibles.

---

## 1. Problema y Enfoque
En gestión cuantitativa de portafolios y análisis de riesgo, sobredimensionar una posición con alta varianza puede destruir capital incluso con esperanza matemática positiva. Este repositorio demuestra una implementación limpia, tipada y verificada con pruebas unitarias de:
- **Criterio de Kelly clásico:** $f^* = \frac{p \cdot b - q}{b}$
- **Kelly Fraccional (Half/Quarter Kelly):** reduce volatilidad y *drawdown* conservando crecimiento compuesto.
- **Límite de exposición por activo (*Risk Cap*) y normalización de portafolio** para garantizar que la asignación total nunca supere el 100% del capital.

## 2. Estructura del Proyecto
```text
kelly-portfolio-optimizer-python/
├── src/
│   └── kelly_optimizer.py    # Motor matemático puro (sin dependencias externas)
├── tests/
│   └── test_kelly.py         # Suite de pruebas unitarias (pytest)
├── .github/workflows/
│   └── ci.yml                # Integración continua (Ruff + Pytest)
└── README.md
```

## 3. Ejecución Rápida
```bash
# Ejecutar simulación con datos sintéticos
python src/kelly_optimizer.py

# Ejecutar pruebas unitarias
pip install pytest ruff
ruff check .
pytest -v
```

---

> **Nota de confidencialidad:** Este repositorio utiliza exclusivamente **datos sintéticos** con fines demostrativos y no contiene datos financieros privados ni código de terceros.
