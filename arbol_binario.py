class Nodo:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class ArbolBinario:
    def __init__(self):
        self.root = None

    def insertar(self, key):
        self.root = self._insertar_rec(self.root, key)

    def _insertar_rec(self, nodo, key):
        if nodo is None:
            return Nodo(key)
        
        if key < nodo.key:
            nodo.left = self._insertar_rec(nodo.left, key)
        elif key > nodo.key:
            nodo.right = self._insertar_rec(nodo.right, key)
        return nodo

    # Método de búsqueda O(log n)
    def buscar(self, key):
        return self._buscar_rec(self.root, key)

    def _buscar_rec(self, nodo, key):
        if nodo is None or nodo.key == key:
            return nodo
        
        if key < nodo.key:
            return self._buscar_rec(nodo.left, key)
        
        return self._buscar_rec(nodo.right, key)