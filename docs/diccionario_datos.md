| Nombre original            | Nombre nuevo            | Descripción                                                                               | Tipo                      | Mes              | Valores / rango                                                                                       |
| -------------------------- | ----------------------- | ----------------------------------------------------------------------------------------- | ------------------------- | ---------------- | ----------------------------------------------------------------------------------------------------- |
| ID                         | —                       | Identificador del cliente                                                                 | Identificador             | —                | 1 a 30,000                                                                                            |
| LIMIT_BAL                  | —                       | Línea de crédito que puede usar el cliente (NT$)                                          | Numérico continuo (razón) | —                | 10,000 a 1,000,000                                                                                    |
| SEX                        | —                       | Sexo del cliente                                                                          | Categórico nominal        | —                | 1 = hombre, 2 = mujer                                                                                 |
| EDUCATION                  | —                       | Nivel educativo del cliente                                                               | Categórico nominal        | —                | 1 = posgrado, 2 = universidad, 3 = secundaria, 4 = otros, 5–6 = desconocido ⚠️, 0 = no documentado ⚠️ |
| MARRIAGE                   | —                       | Estado civil del cliente                                                                  | Categórico nominal        | —                | 1 = casado, 2 = soltero, 3 = otros, 0 = no documentado ⚠️                                             |
| AGE                        | —                       | Edad del cliente                                                                          | Numérico discreto (razón) | —                | 21 a 79                                                                                               |
| PAY_0 … PAY_6              | PAY_SEP … PAY_ABR       | Estado de pago del mes (meses de atraso)                                                  | Categórico ordinal        | Sep → Abr        | -2 a 8 (-2 y 0 no documentados ⚠️)                                                                    |
| BILL_AMT1 … BILL_AMT6      | BILL_SEP … BILL_ABR     | Deuda total del estado de cuenta del mes (NT$)                                            | Numérico continuo         | Sep → Abr        | -339,603 a 1,664,089 (negativo = saldo a favor)                                                       |
| PAY_AMT1 … PAY_AMT6        | PAYAMT_SEP … PAYAMT_ABR | Pago registrado en el estado de cuenta del mes, que abona la deuda del mes anterior (NT$) | Numérico continuo (razón) | Sep → Abr        | 0 a 1,684,259                                                                                         |
| default.payment.next.month | default                 | Target: 1 = no pagó en octubre 2005, 0 = sí pagó                                          | Binario                   | Oct (predicción) | 0 / 1                                                                                                 |

Además:

1. Para las variables `PAY`, explica qué significa -2, -1, 0, 1 y 2 según la documentación. Marca con ⚠️ los valores que la documentación no explica.

El PAY_0, PAY_2, etc representan el estado del pago, y se clasifica:

| PAY_X | Traducción                                |
| ----- | ----------------------------------------- | --- |
| -2    | "No usó la tarjeta"                       | ⚠️  |
| -1    | "Pagó todo a tiempo"                      |
| 0     | "Al día, pagó el mínimo (sigue debiendo)" | ⚠️  |
| 1     | "1 mes de atraso"                         |
| 2     | "2 meses de atraso"                       |
| 3+    | "Atraso grave"                            |

Nota: los valores -2 y 0 no están en la documentación oficial; es la interpretación más aceptada.

- **PAY_6**: Repayment status in April, 2005
- **PAY_5**: Repayment status in May, 2005
- **PAY_4**: Repayment status in June, 2005
- **PAY_3**: Repayment status in July, 2005
- **PAY_2**: Repayment status in August, 2005
- **PAY_0**: Repayment status in September, 2005

2. `EDUCATION` y `MARRIAGE`

- EDUCATION: (1=graduate school, 2=university, 3=high school, 4=others, 5=unknown, 6=unknown)
- MARRIAGE: Marital status (1=married, 2=single, 3=others)

df["EDUCATION"].value_counts() -> El valor de 0 no está documentado

df["MARRIAGE"].value_counts() -> El valor de 0 no está documentado

3. ¿`EDUCATION` debería tratarse como ordinal o nominal? ¿Por qué?

Nominal: aunque 1–3 sí tienen orden (posgrado > universidad > secundaria), los valores "others" y "unknown" no se pueden ubicar en esa jerarquía.
