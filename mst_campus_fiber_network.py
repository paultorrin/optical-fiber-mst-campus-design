import heapq

# Grafo ponderado no dirigido del campus UNTELS (distancias en metros)
NODOS = ["A", "B", "C", "D", "E", "F", "G"]
ARISTAS = [
    ("A", "B", 34), ("F", "E", 46), ("A", "F", 48), ("B", "C", 52),
    ("A", "E", 54), ("A", "C", 56), ("C", "F", 58), ("B", "G", 68),
    ("A", "D", 74), ("B", "D", 76), ("D", "G", 86), ("E", "D", 96),
    ("C", "G", 104),
]

class UnionFind:
    def __init__(self, elementos):
        self.padre = {x: x for x in elementos}
        self.rango = {x: 0 for x in elementos}

    def find(self, x):
        if self.padre[x] != x:
            self.padre[x] = self.find(self.padre[x])
        return self.padre[x]

    def union(self, u, v):
        ru, rv = self.find(u), self.find(v)
        if ru == rv:
            return False
        if self.rango[ru] < self.rango[rv]:
            self.padre[ru] = rv
        elif self.rango[ru] > self.rango[rv]:
            self.padre[rv] = ru
        else:
            self.padre[rv] = ru
            self.rango[ru] += 1
        return True


def kruskal(nodos, aristas):
    uf = UnionFind(nodos)
    mst, traza, total = [], [], 0
    for paso, (u, v, w) in enumerate(sorted(aristas, key=lambda e: e[2]), 1):
        if uf.union(u, v):
            mst.append((u, v, w))
            total += w
            traza.append((paso, f"({u}, {v})", w, f"Aceptada ({len(mst)}/{len(nodos) - 1})", total))
            if len(mst) == len(nodos) - 1:
                break
        else:
            traza.append((paso, f"({u}, {v})", w, "Descartada (ciclo)", total))
    return mst, total, traza

def prim(nodos, aristas, inicio="A"):
    adj = {n: [] for n in nodos}
    for u, v, w in aristas:
        adj[u].append((w, v))
        adj[v].append((w, u))
    visitados = {inicio}
    heap = [(w, inicio, v) for w, v in adj[inicio]]
    heapq.heapify(heap)
    mst, traza, total = [], [], 0
    while heap and len(visitados) < len(nodos):
        w, u, v = heapq.heappop(heap)
        if v in visitados:
            continue
        visitados.add(v)
        mst.append((u, v, w))
        total += w
        traza.append((len(mst), f"({u}, {v})", v, w, total))
        for nw, nv in adj[v]:
            if nv not in visitados:
                heapq.heappush(heap, (nw, v, nv))
    return mst, total, traza

if __name__ == "__main__":
    total_factible = sum(w for _, _, w in ARISTAS)
    mst_k, costo_k, traza_k = kruskal(NODOS, ARISTAS)
    mst_p, costo_p, traza_p = prim(NODOS, ARISTAS, inicio="A")

    assert costo_k == costo_p and len(mst_k) == len(NODOS) - 1
    ahorro_m = total_factible - costo_k
    ahorro_pct = (ahorro_m / total_factible) * 100

    print("=== TRAZA KRUSKAL ===")
    for fila in traza_k:
        print(fila)
    print("\n=== TRAZA PRIM (desde A) ===")
    for fila in traza_p:
        print(fila)
    print(f"\nTotal tendidos factibles: {total_factible} m ({len(ARISTAS)} enlaces)")
    print(f"AEM óptimo (Kruskal = Prim): {costo_k} m ({len(mst_k)} enlaces)")
    print(f"Ahorro: {ahorro_m} m ({ahorro_pct:.2f} %)")
