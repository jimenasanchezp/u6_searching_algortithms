# busqueda_binaria.py

def busqueda_binaria(arr, x):
    """
    Complejidad: O(log n)
    Requiere que la lista esté ORDENADA.
    """
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1