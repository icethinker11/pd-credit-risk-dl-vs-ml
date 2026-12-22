1. **Pregunta de negocio:** ¿qué quiere lograr el banco?

El banco quiere reducir la pérdida esperada promedio de sus clientes.

2. **Pregunta de datos:** escríbela en una frase que empiece con "Dado el historial de…".

Dado el historial del periodo de abril a septiembre, ¿el cliente caerá en default el siguiente mes?

3. **Usuario del modelo:** ¿qué área lo usaría?

El área de validación de crédito y el área de finanzas, en cuanto a presupuesto.

4. **Decisión:** ¿qué acción se toma con la predicción?

El área de validación de crédito realizaría acciones proactivas de cobranza preventiva. Además, con estas predicciones es posible estimar un monto específico cada mes para amortiguar las pérdidas, del cual se encargaría el área de presupuestos.

5. **Datos permitidos:** lista los grupos de variables que sí puedes usar y da **un ejemplo** de dato que no podrías usar porque causaría fuga.

Las variables que se pueden usar son: 'LIMIT_BAL', 'SEX', 'EDUCATION', 'MARRIAGE', 'AGE', 'PAY_0', 'PAY_2', 'PAY_3', 'PAY_4', 'PAY_5', 'PAY_6', 'BILL_AMT1', 'BILL_AMT2', 'BILL_AMT3', 'BILL_AMT4', 'BILL_AMT5', 'BILL_AMT6', 'PAY_AMT1', 'PAY_AMT2', 'PAY_AMT3', 'PAY_AMT4', 'PAY_AMT5' y 'PAY_AMT6'. Se excluye 'default.payment.next.month', ya que es la variable objetivo (target).

Un ejemplo de data leakage sería un PAY_X de octubre, ya que muestra directamente el estado del cliente en octubre: si de septiembre a octubre acumula 1 mes de atraso, ya se sabe que en octubre empezó a retrasarse.

6. **Costos:** valor supuesto de FN y FP, con 2 líneas de justificación.

FN: le cuesta al banco cada cliente clasificado como que no caerá en default, pero que en realidad sí cae. Aquí hay más pérdida por la EAD, ya que ese dinero tiene un alto riesgo de perderse.

FP: le cuesta al banco cada cliente clasificado como propenso al default, pero que en realidad no lo es. El banco no pierde dinero, pero puede perder a un buen cliente.

Le pondría al FN un costo de 3 y al FP un costo de 1. El costo por no detectar a quienes entran en default es mayor: si bien en un FP está en juego la confianza del cliente, en un FN existe un riesgo real de pérdida de dinero.

7. **Métricas:** una técnica y una de negocio.

Recall: de todos los morosos reales, cuántos detectó el modelo.

AUC: qué tan bien ordenan los modelos a los clientes de más a menos riesgoso.

La métrica de negocio a usar será la pérdida evitada, es decir, la pérdida que el banco podría tener pero que logra evitar.

8. **Pregunta extra:** si un modelo dijera "nadie hace default", ¿qué accuracy tendría con 22 % de defaults? ¿Por qué sería inútil para el banco?

Si el modelo dice que nadie hace default, acierta con el 78% de clientes que sí pagan, así que su accuracy sería 78%. Pero no detecta a ninguno del 22% que no paga, por lo que es inútil para el banco: el accuracy alto engaña cuando las clases están desbalanceadas.
