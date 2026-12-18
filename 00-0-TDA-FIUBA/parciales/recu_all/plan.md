Tu jugada óptima es apuntar a la **Opción 7** de tu script combinada con **Backtracking como seguro de vida en el segundo recuperatorio**, rindiendo **3 temas por fecha** (1 hora promedio por ejercicio).

La razón matemática es simple: si subís **DyC (`B-` $\to$ `B`, +1 pt)** y **PD (`B=` $\to$ `B`, +2 pts)** —donde ya estás en 9/10 y 8.5/10—, arrancás con un piso sólido de 12 puntos entre Flujo, DyC y PD. Eso te deja necesitando **13 puntos entre los 4 temas restantes**, lo que te permite sacar `B` en Greedy, PL y Reducciones sin siquiera tener que tocar Backtracking (tu tema más flojo y el más castigado por detalles de implementación en la rúbrica), o usar Backtracking en el segundo recuperatorio para cubrir cualquier `B-` que se te escape.

---

## División estratégica de los recuperatorios

| Instancia | Temas a rendir (3 hs totales) | Objetivo en puntos | Rol estratégico |
| --- | --- | --- | --- |
| **1.er Recuperatorio** *(en 1 semana)* | 1. **Programación Lineal** (`M` $\to$ `B`)<br>

<br>2. **Greedy** (`R` $\to$ `B`)<br>

<br>3. **División y Conquista** (`B-` $\to$ `B`) | **+8 puntos**<br>

<br>*(Llevás el total de 12 a 20 pts)* | **Asegurás aprobar la materia** (llegás a los 5 temas aprobados) estudiando solo 2 temas pendientes donde ya estás 7/10 y 1 tema donde estás 9/10. |
| **2.do Recuperatorio** | 1. **Programación Dinámica** (`B=` $\to$ `B`)<br>

<br>2. **Reducciones** (`R` $\to$ `B`)<br>

<br>3. **Backtracking** *(comodín / respaldo)* | **+5 puntos mínimos**<br>

<br>*(Llevás el total de 20 a $\ge$ 25 pts)* | **Vas a buscar el 10 sin presión de aprobar.** Si clavás `B` en PD y Reducciones ya llegás a 25; si Reducciones te baja a `B-`, un `B=` en BT te salva el 10. |

* **Por qué no meter 4 temas en un mismo recuperatorio:** En 3 horas, 4 ejercicios te dan 45 minutos por tema sin margen de error. Con 3 ejercicios tenés **60 minutos reales por tema** para plantear, escribir limpio, revisar casos borde y justificar complejidades sin regalar puntos por apuro.


* **Orden de resolución dentro del 1.er Recuperatorio:** Arrancá por **DyC** (te da confianza en 35-40 minutos y asegurás el `+1`), seguí con **PL** (no lleva código, solo modelado matemático, así que no te trabás debuggeando) y dejá **Greedy** para cerrar con la cabeza fría.



---

## Plan de estudio para esta semana (Camino al 1.er Recuperatorio)

Como tenés 7 días, no disperses energía mirando Backtracking ni Reducciones ahora. Concentrá el 100% en cerrar estos tres temas al nivel `B` según los criterios de corrección de la cátedra:

### 1. Programación Lineal (45% del tiempo de estudio)

Es el tema más rentable para aprobar porque **no requiere código ni pseudocódigo**, pero la cátedra anula (`M`) o baja a `R` por errores formales muy específicos:

* **Checklist obligatorio antes de entregar el modelo:**
1. Definí explícitamente **qué representa cada variable y su dominio** (Binaria $\in \{0,1\}$, Entera $\in \mathbb{N}_0$, Continua $\in \mathbb{R}_{\ge 0}$) *antes* de usarla en una ecuación.


2. Aclará qué símbolos son **constantes/datos de entrada** para que no parezcan variables no lineales.


3. **Nunca multipliques dos variables** ni uses operadores ilegales (`!=`, `min`, `max` directos).


4. Explicá en una oración **qué restringe cada familia de inecuaciones** y **qué busca la función objetivo** (sin explicación, el ejercicio queda `R`).




* **Qué practicar:** Dominá los 4 patrones clásicos de modelado: activación/Big-M ($x_i \le M \cdot y_i$ y exclusión mutua con $y_i + y_j \le 1$), cobertura/selección ($\sum x_i \ge 1$), asignación ($x_{i,j} \in \{0,1\}$) y linealización de máximos/mínimos ($Z \ge \text{expresión}_i$).

### 2. Greedy (40% del tiempo de estudio)

Tu nivel base ya está (7/10); lo que define si sacás `B` o `B-` en el parcial es no comerte las tres preguntas teóricas que acompañan al código:

* **Checklist obligatorio en la hoja:**
1. **Regla greedy y óptimo local:** Explicá explícitamente cuál es el criterio de elección local en cada paso (decir *"busca una sucesión de óptimos locales para llegar al global"* se califica directo como `B-`).


2. **Mutabilidad de estado:** Verificá si ordenar al principio alcanza (como Kruskal o Scheduling) o si cada decisión cambia el estado de los elementos restantes y necesitás un heap/cola de prioridad para recalcular el óptimo local en cada iteración.


3. **Optimalidad y complejidad:** Si es óptimo, alcanza con una justificación clara y puntual (no hace falta la demostración formal del TP); si no es óptimo, dá un contraejemplo concreto. No te olvides de sumar el costo del ordenamiento (`O(n log n)`) a la complejidad final.





### 3. División y Conquista (15% del tiempo de estudio)

Como ya estás 9/10 y tenés `B-`, solo necesitás hacer 3 o 4 ejercicios de parcial para pulir los dos detalles por los que bajan nota:

* Escribí la **ecuación de recurrencia ANTES del código** (ponerla después se considera error conceptual y baja a `B-`).


* Verificá que el costo de partir y combinar $f(n)$ esté bien acotado y que los índices recursivos (`medio + 1` / `medio - 1`) no entren en bucle infinito en arreglos de tamaño 2.



---

## Cómo encarar el 2.do Recuperatorio (después de rendir el 1.ro)

Una vez que tengas los 5 temas aprobados en el bolsillo, vas a tener toda la ventana hasta el segundo recuperatorio para preparar **PD** y **Reducciones** sin el estrés de quedarte libre:

* **Programación Dinámica (`B=` $\to$ `B`):** Practicá exclusivamente la **reconstrucción separada**. En el parcial, escribí primero la ecuación de recurrencia (nunca del estilo `Opt[i] = min(Opt[i], ...)` donde depende de sí mismo), después la función que llena la tabla, y aparte una función `reconstruir(OPT, ...)` que recorra desde el final hacia atrás chequeando qué rama igualó el valor óptimo.


* **Reducciones (`R` $\to$ `B`):** Mecanizá la estructura fija que exige la rúbrica para que si te sale la transformación tengas el `B` asegurado: (1) planteo del problema en **versión de decisión**, (2) código del **validador polinomial** + justificación de su complejidad, (3) **transformación polinomial** con un ejemplo no trivial dibujado, y (4) demostración de **ida y vuelta ($\iff$)**.


* **Backtracking (respaldo):** Dejalo para los últimos 2 días previos al segundo recuperatorio solo para repasar el esqueleto limpio (estado único modificado *in-place* con `append`/`pop`, copia con `[:]` únicamente al actualizar el óptimo, y una poda de optimalidad simple), por si necesitás rascar 1 o 2 puntos extra.




