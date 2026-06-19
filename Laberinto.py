import copy
import time


LABERINTO = [
    ['F',  1,  1,  1,  0,  1,  1,  1,  1],
    [-2,  0,  0, -1,  0,  1,  0,  1,  0],
    [ 1,  1,  0,  1,  1,  1,  0,  1,  0],
    [ 0,  1,  0, -1,  0,  0,  0, -1,  0],
    [ 1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1,  0,  0,  0,  0,  0,  0,  1,  1],
    [ 1,  1,  1,  1, -1,  1,  1,  1,  0],
    [ 1,  0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1]
]

FILAS = len(LABERINTO)
COLUMNAS = len(LABERINTO[0])

INICIO_X, INICIO_Y = 8, 0
FIN_X, FIN_Y = 0, 0


MOVIMIENTOS = [
    (1, 0, "abajo"),
    (0, 1, "derecha"),
    (-1, 0, "arriba"),
    (0, -1, "izquierda")
]

def obtener_valor(celda):
    """Convierte caracteres 'I' y 'F' a valor numérico 1."""
    if celda == 'I' or celda == 'F':
        return 1
    return celda

def imprimir_matriz(matriz):
    """Imprime la matriz de forma legible."""
    for fila in matriz:
        print(" ".join(f"{str(celda):>3}" for celda in fila))
    print()

def resolver_laberinto():

    camino = copy.deepcopy(LABERINTO)
    
    visitados = [[False for _ in range(COLUMNAS)] for _ in range(FILAS)]
    
    print("--- LABERINTO ORIGINAL ---")
    imprimir_matriz(LABERINTO)
    print("Iniciando búsqueda paso a paso...\n")
    
    
    vidas_iniciales = 3
    visitados[INICIO_X][INICIO_Y] = True
    camino[INICIO_X][INICIO_Y] = '*'
    
    if backtracking(INICIO_X, INICIO_Y, vidas_iniciales, camino, visitados, paso=1):
        print("¡RESULTADO: El ratón logró salir con éxito!")
        print("\n--- MATRIZ CON EL CAMINO DE SALIDA (*) ---")
        imprimir_matriz(camino)
    else:
        print("¡RESULTADO: No se encontró ningún camino viable para salir!")

def backtracking(x, y, vidas, camino, visitados, paso):
    
    if x == FIN_X and y == FIN_Y:
        return True
    
    
    for dx, dy, direccion in MOVIMIENTOS:
        nx, ny = x + dx, y + dy
        
        
        if 0 <= nx < FILAS and 0 <= ny < COLUMNAS:
            
            if not visitados[nx][ny] and LABERINTO[nx][ny] != 0:
                
                valor_celda = obtener_valor(LABERINTO[nx][ny])
                nuevas_vidas = vidas
                
            
                if valor_celda == -1:
                    nuevas_vidas -= 1
                elif valor_celda == -2:
                    nuevas_vidas -= 2
                
                
                if nuevas_vidas > 0:
                    
                    visitados[nx][ny] = True
                    respaldo_celda = camino[nx][ny]
                    camino[nx][ny] = '*'
                    
        
                    print(f"Paso {paso}: Mueve {direccion} a ({nx}, {ny}) | Vidas restantes: {nuevas_vidas}")
                    
                    
                    if backtracking(nx, ny, nuevas_vidas, camino, visitados, paso + 1):
                        return True
                    
                    
                    visitados[nx][ny] = False
                    camino[nx][ny] = respaldo_celda

    return False

if __name__ == "__main__":
    resolver_laberinto()
