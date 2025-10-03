"""
Algoritmos Matemáticos del Profesor
VERSIÓN COMPLETAMENTE FUNCIONAL
"""

import numpy as np
from scipy.optimize import fsolve

# ==================== MATRICES ====================

def sumar_matrices(A, B):
    """Suma de matrices"""
    A1 = np.array(A, dtype=float)
    B1 = np.array(B, dtype=float)
    return (A1 + B1).tolist()

def multiplicar_matrices(A, B):
    """Multiplicación de matrices"""
    A1 = np.array(A, dtype=float)
    B1 = np.array(B, dtype=float)
    return np.dot(A1, B1).tolist()

def determinante_matriz(A):
    """Determinante"""
    A1 = np.array(A, dtype=float)
    return float(np.linalg.det(A1))

def inversa_matriz(A):
    """Matriz inversa"""
    A1 = np.array(A, dtype=float)
    return np.linalg.inv(A1).tolist()

# ==================== ECUACIONES LINEALES ====================

def gauss_elimination(A, b):
    """Método de Gauss"""
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    n = len(b)
    M = np.hstack([A, b.reshape(-1,1)])
    
    for k in range(n):
        max_row = np.argmax(abs(M[k:,k])) + k
        M[[k, max_row]] = M[[max_row, k]]
        
        for i in range(k+1, n):
            if M[k][k] != 0:
                factor = M[i][k] / M[k][k]
                M[i] = M[i] - factor * M[k]
    
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        if M[i,i] != 0:
            x[i] = (M[i, -1] - np.dot(M[i,i+1:n], x[i+1:n])) / M[i,i]
    
    return x.tolist()

def gauss_jordan(A, b):
    """Método de Gauss-Jordan"""
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    n = len(b)
    M = np.hstack([A, b.reshape(-1,1)])
    
    for k in range(n):
        if M[k][k] != 0:
            M[k] = M[k] / M[k][k]
        for i in range(n):
            if i != k:
                M[i] = M[i] - M[i][k] * M[k]
    
    return M[:, -1].tolist()

def jacobi(A, b, tol=1e-6, max_iter=100):
    """Método de Jacobi"""
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    n = len(b)
    x = np.zeros(n)
    
    for _ in range(max_iter):
        x_new = np.zeros(n)
        for i in range(n):
            s = sum(A[i][j]*x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - s) / A[i][i]
        if np.linalg.norm(x_new - x, ord=np.inf) < tol:
            return x_new.tolist()
        x = x_new
    return x.tolist()

def gauss_seidel(A, b, tol=1e-6, max_iter=100):
    """Método de Gauss-Seidel"""
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    n = len(b)
    x = np.zeros(n)
    
    for _ in range(max_iter):
        x_new = np.copy(x)
        for i in range(n):
            s = sum(A[i][j]*x_new[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - s) / A[i][i]
        if np.linalg.norm(x_new - x, ord=np.inf) < tol:
            return x_new.tolist()
        x = x_new
    return x.tolist()

# ==================== BISECCIÓN Y SECANTE ====================

def bisection_iterations(func, a, b, tol=1e-8, maxit=100):
    """Método de bisección"""
    fa, fb = func(a), func(b)
    if fa*fb > 0:
        raise ValueError("No hay cambio de signo en [a,b]")
    
    rows = []
    for k in range(1, maxit + 1):
        r = (a + b) / 2.0
        fr = func(r)
        rows.append((k, a, b, r, fr))
        
        if abs(fr) < tol or (b - a) / 2.0 < tol:
            break
            
        if fa * fr < 0:
            b, fb = r, fr
        else:
            a, fa = r, fr
    
    return rows

def secant_iterations(func, x0, x1, tol=1e-8, maxit=100):
    """Método de la secante"""
    rows = []
    for k in range(1, maxit + 1):
        fx0, fx1 = func(x0), func(x1)
        if abs(fx1 - fx0) < 1e-14:
            raise ZeroDivisionError("Denominador muy pequeño")
        
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        fx2 = func(x2)
        rows.append((k, x0, x1, x2, fx1, fx2))
        
        if abs(x2 - x1) < tol or abs(fx2) < tol:
            break
            
        x0, x1 = x1, x2
    
    return rows

# ==================== UTILIDADES ====================

def validar_matriz(texto):
    """Convierte texto a matriz"""
    filas = texto.strip().split('\n')
    matriz = []
    for fila in filas:
        if fila.strip():
            elementos = [float(x.strip()) for x in fila.split(',')]
            matriz.append(elementos)
    return matriz

def formatear_matriz(matriz, dec=4):
    """Formatea matriz para mostrar"""
    resultado = ""
    for fila in matriz:
        fila_str = "  ".join([f"{num:>{dec+6}.{dec}f}" for num in fila])
        resultado += f"[{fila_str}]\n"
    return resultado

def formatear_iteraciones_biseccion(rows):
    """Formatea iteraciones de bisección"""
    resultado = "Iter |    a    |    b    |    r    |   f(r)   \n"
    resultado += "-" * 50 + "\n"
    for i, (k, a, b, r, fr) in enumerate(rows[:6]):
        resultado += f" {k:2d}  | {a:7.4f} | {b:7.4f} | {r:7.4f} | {fr:8.2e}\n"
    if len(rows) > 6:
        resultado += " ... |   ...   |   ...   |   ...   |   ...\n"
        k, a, b, r, fr = rows[-1]
        resultado += f" {k:2d}  | {a:7.4f} | {b:7.4f} | {r:7.4f} | {fr:8.2e}\n"
    return resultado

def formatear_iteraciones_secante(rows):
    """Formatea iteraciones de secante"""
    resultado = "Iter |   x0    |   x1    |   x2    |  f(x1)  |  f(x2)  \n"
    resultado += "-" * 55 + "\n"
    for k, x0, x1, x2, fx1, fx2 in rows:
        resultado += f" {k:2d}  | {x0:7.4f} | {x1:7.4f} | {x2:7.4f} | {fx1:7.2e} | {fx2:7.2e}\n"
    return resultado

def crear_funcion(expresion):
    """Crea función desde string"""
    def func(x):
        from numpy import sin, cos, tan, exp, log, sqrt, pi, e
        return eval(expresion)
    return func

def resolver_sistema_nolineal(expr1, expr2, x0, y0):
    """Resuelve sistema no lineal con fsolve"""
    def sistema(vars):
        from numpy import sin, cos, tan, exp, log, sqrt, pi, e
        x, y = vars
        f1 = eval(expr1)
        f2 = eval(expr2)
        return [f1, f2]
    
    return fsolve(sistema, [x0, y0]).tolist()