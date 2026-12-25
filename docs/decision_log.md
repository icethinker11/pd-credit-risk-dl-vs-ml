PAY -2 y 0 (septiembre): se mantienen como están.

¿Por qué?

1. Cada código tiene un riesgo distinto:
   - -2 (no usó la tarjeta): 13.2% de default
   - 0 (pagó el mínimo): 12.8% de default
   - -1 (pagó todo): 16.8% de default
2. Si se juntan en un solo grupo de "sin atraso", se mezclarían clientes con riesgos diferentes y el modelo ya no podría distinguirlos.
3. Son miles de clientes en cada grupo, así que estas tasas son confiables y no se deben al azar.

Nota: -2 y 0 sí tienen tasas parecidas entre sí; se revisará en el EDA si conviene juntar solo esos dos.

EDUCATION 0, 5 y 6: se agrupan en 4 (others).

¿Por qué?

1. No tienen un significado claro:
   - 0 no aparece en la documentación.
   - 5 y 6 dicen "unknown" (dos códigos para lo mismo).
2. Son pocos casos (345 en total, cerca del 1%), así que eliminarlos haría perder clientes sin necesidad.
3. Se comportan parecido a "others":
   - 4 (others): 5.7% de default
   - 5: 6.4% de default
   - 6: 15.7% de default
   - 0: 0% de default
     Todos están por debajo del promedio (22.1%), así que juntarlos no mezcla clientes con riesgos muy distintos.
4. Al juntarlos, el grupo crece a 468 clientes y su tasa se vuelve más confiable.

Nota: el 6 tiene una tasa algo más alta (15.7%), pero son solo 51 casos, así que su tasa es poco confiable y pesa poco dentro del grupo.

MARRIAGE 0: se agrupa en 3 (others).

¿Por qué?

1. El valor 0 no aparece en la documentación.
2. Son muy pocos casos (54, el 0.18%), así que agruparlo no cambia nada importante y eliminarlo haría perder clientes sin necesidad.

BILL_AMT negativos: se mantienen como están.

¿Por qué?

1. Un valor negativo indica saldo a favor: el cliente pagó más de lo que debía.
2. Su tasa de default (18.5% en septiembre) es algo menor que el promedio (22.1%), así que puede aportar información.
3. Se usarán en S8 para crear una variable nueva (ej. tiene_saldo_a_favor).
