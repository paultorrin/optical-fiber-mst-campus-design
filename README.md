# ta_grupo4_red_fibra_optica_aem
# Diseño de una red de fibra óptica de costo mínimo para un campus universitario mediante teoría de grafos

## Descripción
Script reproducible en Python (`red_fibra_optica_aem.py`) que modela el tendido de fibra óptica de un campus universitario como un grafo ponderado no dirigido de 7 nodos y 13 tendidos factibles (852 m acumulados) y calcula su Árbol de Expansión Mínima (322 m) mediante los algoritmos de Kruskal y Prim.

## Propósito
Servir como respaldo reproducible y verificable del diseño de red del trabajo aplicativo, contrastando la longitud óptima de cableado (322 m) frente a la línea base no optimizada (852 m, ahorro de 530 m o 62.21 %) y validando la convergencia entre ambos algoritmos.

## Función del código
* Construye y valida el grafo ponderado con los 7 nodos y 13 enlaces factibles y sus distancias en metros.
* Ejecuta el algoritmo de Kruskal (ordenamiento por peso y estructura *Union-Find* para evitar ciclos) y el algoritmo de Prim (expansión desde un nodo inicial mediante cola de prioridad con `heapq`).
* Imprime las trazas, enlaces seleccionados y longitudes totales para verificar la coincidencia de resultados (322 m en 6 enlaces) y el ahorro frente a los 852 m.

## Ejecución
```bash
python red_fibra_optica_aem.py
