from collections import deque



visitados = []
pila = ["Urubamba"]

while pila:
    pueblo = pila.pop()

    if pueblo not in visitados:
        visitados.append(pueblo)

        for vecino in reversed(grafo[pueblo]):
            if vecino not in visitados:
                pila.append(vecino)

print("Recorrido DFS:", visitados)
