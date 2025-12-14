def busqueda_lineal(arr, x):
    """
    Complejidad: O(n)
    Útil para listas desordenadas o pequeñas.
    """
    for i in range(len(arr)):
        if arr[i] == x:
            return i
    return -1