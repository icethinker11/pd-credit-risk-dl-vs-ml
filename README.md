# PD Credit Risk: Modelo de Probabilidad de Default con Machine Learning

Modelado de la Probabilidad de Incumplimiento (PD, _Probability of Default_) de clientes de tarjetas de crédito y su traducción a una política de crédito: desde el problema de negocio hasta un modelo interpretable, calibrado y listo para tomar decisiones.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## 🎯 Motivación

El riesgo crediticio se descompone tradicionalmente (marco de Basilea) en tres componentes: **PD** (Probability of Default), **LGD** (Loss Given Default) y **EAD** (Exposure at Default), con los que se calcula la pérdida esperada:

**Pérdida esperada = PD × LGD × EAD**

Este proyecto se enfoca en el componente **PD**: la probabilidad de que un cliente no pague su tarjeta el mes siguiente. Un banco que estima bien esa probabilidad puede actuar a tiempo: ajustar líneas de crédito, priorizar la cobranza preventiva o rediseñar sus políticas de aprobación.

**Pregunta del proyecto:** ¿Qué tan bien se puede anticipar el default de un cliente con su historial de 6 meses, y qué política de crédito permitiría reducir la pérdida esperada del banco?

**Nota de alcance:** el proyecto modela únicamente el componente PD; LGD y EAD se usan como supuestos en la simulación de políticas.

## 📊 Datos

- **Fuente:** [Default of Credit Card Clients Dataset](https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients-dataset) (UCI Machine Learning Repository).
- **Contexto:** clientes de tarjetas de crédito en Taiwán, abril–septiembre de 2005. Montos en dólares taiwaneses (NT$).
- **Tamaño:** 30,000 clientes y 25 variables.
- **Target:** `default.payment.next.month` (1 = no pagó en octubre de 2005). Tasa de default: **22.1 %**.

| Grupo | Variables | Qué representan |
|---|---|---|
| Perfil | `LIMIT_BAL`, `SEX`, `EDUCATION`, `MARRIAGE`, `AGE` | Línea de crédito y datos demográficos |
| Estado de pago | `PAY_0`, `PAY_2` … `PAY_6` | Meses de atraso en cada mes (sep → abr) |
| Facturación | `BILL_AMT1` … `BILL_AMT6` | Deuda acumulada en el estado de cuenta (sep → abr) |
| Pagos | `PAY_AMT1` … `PAY_AMT6` | Monto abonado en cada periodo (sep → abr) |

## 🧭 Enfoque

El proyecto avanza por etapas, cada una con su entregable:

| Etapa | Contenido | Entregable |
|---|---|---|
| 0. Entorno | Estructura del repo y primer diagnóstico | Repo reproducible |
| 1. Negocio | Riesgo crediticio, PD/LGD/EAD, costos de cada error, fuga de información | Planteamiento del problema |
| 2. Calidad de datos | Diccionario de datos, códigos no documentados, montos negativos | Registro de decisiones de limpieza |
| 3. EDA | Desbalance, default por segmento, pruebas estadísticas, comportamiento en el tiempo | Insights de negocio |
| 4. Feature engineering | Utilización, ratio de pago, atrasos, tendencia de deuda, WoE e IV | Variables nuevas + ranking de IV |
| 5. Modelado | Baselines, regresión logística, árboles, Random Forest, XGBoost / LightGBM | Tabla comparativa de modelos |
| 6. Evaluación de riesgo | AUC, Gini, KS, lift por deciles, calibración y umbral por costos | Reporte de métricas + umbral recomendado |
| 7. Interpretabilidad y equidad | SHAP global y local, métricas por grupo, model card | Explicaciones + model card |
| 8. Producto | Scorecard, bandas de riesgo, simulación de política, diseño de A/B test | Política recomendada + presentación |
| 9. Portafolio | Reproducibilidad, modelo serializado y demo | Repo final + demo |

### ➕ Extra: Deep Learning vs. Machine Learning

Como extensión opcional, se entrenará una red neuronal (MLP en PyTorch) y se comparará con los modelos de machine learning en rendimiento e interpretabilidad, para responder: ¿justifica la complejidad adicional del deep learning su uso en un modelo de PD con datos tabulares?

## 📁 Estructura del repositorio

```
pd-credit-risk-dl-vs-ml/
├── configs/          # Parámetros del proyecto (base.yaml)
├── data/
│   ├── raw/          # Dataset original (no se modifica)
│   └── processed/    # Datos limpios y con features
├── docs/             # Decisiones, planteamiento, model card
├── notebooks/
│   ├── 00_setup.ipynb              # E0 · Entorno y diagnóstico
│   ├── 01_negocio.ipynb            # E1 · Problema de negocio
│   ├── 02a_diccionario.ipynb       # E2 · Diccionario de datos
│   ├── 02b_auditoria.ipynb         # E2 · Calidad de datos
│   ├── 03_eda.ipynb                # E3 · Análisis exploratorio
│   ├── 04_features.ipynb           # E4 · Feature engineering
│   ├── 05_modelado.ipynb           # E5 · Modelos de ML
│   ├── 06_evaluacion.ipynb         # E6 · Métricas y calibración
│   ├── 07_explicabilidad.ipynb     # E7 · SHAP y equidad
│   ├── 08_politica.ipynb           # E8 · Scorecard y política
│   └── 09_extra_dl.ipynb           # Extra · Deep learning
├── src/              # Código reutilizable (preprocessing, train, evaluate)
├── requirements.txt
└── README.md
```

## 📈 Resultados

🚧 En progreso.

## ⚙️ Entorno

- Python 3.10.11
- Instalación: `python -m venv .venv`, activar el entorno y `pip install -r requirements.txt`
