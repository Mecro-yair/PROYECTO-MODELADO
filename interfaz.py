"""
Interfaz Gráfica - VERSIÓN COMPLETAMENTE FUNCIONAL
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import numpy as np
import algoritmos as alg

# Colores
COLOR_PRIMARY = "#2C3E50"
COLOR_SECONDARY = "#3498DB"
COLOR_ACCENT = "#E74C3C"
COLOR_SUCCESS = "#27AE60"
COLOR_BG = "#ECF0F1"
COLOR_CARD = "#FFFFFF"

class CalculadoraMatematica:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Matemática - Algoritmos del Profesor")
        self.root.geometry("1100x750")
        self.root.configure(bg=COLOR_BG)
        
        self.configurar_estilos()
        self.crear_header()
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        self.crear_pestaña_matrices()
        self.crear_pestaña_lineales()
        self.crear_pestaña_biseccion_secante()
        self.crear_pestaña_sistemas_no_lineales()
    
    def configurar_estilos(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TNotebook', background=COLOR_BG, borderwidth=0)
        style.configure('TNotebook.Tab', background=COLOR_CARD, foreground=COLOR_PRIMARY,
                       padding=[20, 10], font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', COLOR_SECONDARY)],
                 foreground=[('selected', 'white')])
        
        style.configure('Primary.TButton', background=COLOR_SECONDARY, foreground='white',
                       padding=[20, 10], font=('Segoe UI', 10, 'bold'), borderwidth=0)
        style.configure('Success.TButton', background=COLOR_SUCCESS, foreground='white',
                       padding=[15, 8], font=('Segoe UI', 9, 'bold'))
        
        style.configure('Card.TLabelframe', background=COLOR_CARD, foreground=COLOR_PRIMARY,
                       borderwidth=2, relief='flat')
        style.configure('Card.TLabelframe.Label', background=COLOR_CARD,
                       foreground=COLOR_PRIMARY, font=('Segoe UI', 11, 'bold'))
    
    def crear_header(self):
        header = tk.Frame(self.root, bg=COLOR_PRIMARY, height=80)
        header.pack(fill='x')
        
        tk.Label(header, text="🧮 CALCULADORA MATEMÁTICA",
                font=('Segoe UI', 22, 'bold'), bg=COLOR_PRIMARY, fg='white').pack(
                side='left', padx=30, pady=20)
        
        tk.Label(header, text="Algoritmos Numéricos del Profesor",
                font=('Segoe UI', 11), bg=COLOR_PRIMARY, fg='#BDC3C7').pack(side='left')
    
    def crear_pestaña_matrices(self):
        frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(frame, text="📊 MATRICES")
        
        container = tk.Frame(frame, bg=COLOR_BG)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        tk.Label(container, text="Álgebra Matricial", font=('Segoe UI', 18, 'bold'),
                bg=COLOR_BG, fg=COLOR_PRIMARY).pack(anchor='w', pady=(0, 20))
        
        # Entrada
        entrada_card = ttk.LabelFrame(container, text="📝 Entrada de Matrices",
                                     style='Card.TLabelframe', padding=20)
        entrada_card.pack(fill='x', pady=(0, 15))
        
        grid = tk.Frame(entrada_card, bg=COLOR_CARD)
        grid.pack(fill='x')
        
        tk.Label(grid, text="Matriz A", font=('Segoe UI', 11, 'bold'),
                bg=COLOR_CARD, fg=COLOR_PRIMARY).grid(row=0, column=0, sticky='w')
        self.matriz_a = scrolledtext.ScrolledText(grid, height=4, width=35,
                                                  font=('Consolas', 10))
        self.matriz_a.grid(row=1, column=0, padx=(0, 15))
        self.matriz_a.insert('1.0', "1, 2\n3, 4")
        
        tk.Label(grid, text="Matriz B", font=('Segoe UI', 11, 'bold'),
                bg=COLOR_CARD, fg=COLOR_PRIMARY).grid(row=0, column=1, sticky='w')
        self.matriz_b = scrolledtext.ScrolledText(grid, height=4, width=35,
                                                  font=('Consolas', 10))
        self.matriz_b.grid(row=1, column=1)
        self.matriz_b.insert('1.0', "5, 6\n7, 8")
        
        # Botones
        ops_card = ttk.LabelFrame(container, text="⚙️ Operaciones",
                                 style='Card.TLabelframe', padding=20)
        ops_card.pack(fill='x', pady=(0, 15))
        
        botones = tk.Frame(ops_card, bg=COLOR_CARD)
        botones.pack()
        
        ttk.Button(botones, text="➕ Suma", style='Primary.TButton',
                  command=lambda: self.op_matriz('suma')).grid(row=0, column=0, padx=5)
        ttk.Button(botones, text="✖️ Mult", style='Primary.TButton',
                  command=lambda: self.op_matriz('mult')).grid(row=0, column=1, padx=5)
        ttk.Button(botones, text="🔢 Det", style='Success.TButton',
                  command=lambda: self.op_matriz('det')).grid(row=0, column=2, padx=5)
        ttk.Button(botones, text="🔄 Inv", style='Success.TButton',
                  command=lambda: self.op_matriz('inv')).grid(row=0, column=3, padx=5)
        
        # Resultado
        result_card = ttk.LabelFrame(container, text="📋 Resultado",
                                    style='Card.TLabelframe', padding=15)
        result_card.pack(fill='both', expand=True)
        
        self.result_mat = scrolledtext.ScrolledText(result_card, height=12,
                                                    font=('Consolas', 10), bg='#F8F9FA')
        self.result_mat.pack(fill='both', expand=True)
    
    def crear_pestaña_lineales(self):
        frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(frame, text="📐 ECUACIONES LINEALES")
        
        container = tk.Frame(frame, bg=COLOR_BG)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(container, text="Sistemas de Ecuaciones Lineales",
                font=('Segoe UI', 18, 'bold'), bg=COLOR_BG, fg=COLOR_PRIMARY).pack(
                anchor='w', pady=(0, 20))
        
        # Entrada
        entrada_card = ttk.LabelFrame(container, text="📝 Sistema de Ecuaciones",
                                     style='Card.TLabelframe', padding=20)
        entrada_card.pack(fill='x', pady=(0, 15))
        
        tk.Label(entrada_card, text="Matriz aumentada [A|b]",
                font=('Segoe UI', 11, 'bold'), bg=COLOR_CARD).pack(anchor='w')
        tk.Label(entrada_card, text="Ejemplo: 2x+3y=8, x-y=1 → Escribir: 2,3,8 ↵ 1,-1,1",
                font=('Segoe UI', 9), bg=COLOR_CARD, fg='#7F8C8D').pack(anchor='w')
        
        self.sistema = scrolledtext.ScrolledText(entrada_card, height=6, font=('Consolas', 10))
        self.sistema.pack(fill='x', pady=5)
        self.sistema.insert('1.0', "2, 3, 8\n1, -1, 1")
        
        # Botones
        metodos_card = ttk.LabelFrame(container, text="🔧 Métodos",
                                     style='Card.TLabelframe', padding=20)
        metodos_card.pack(fill='x', pady=(0, 15))
        
        botones = tk.Frame(metodos_card, bg=COLOR_CARD)
        botones.pack()
        
        ttk.Button(botones, text="🔺 Gauss", style='Primary.TButton',
                  command=lambda: self.resolver_lineal('gauss')).grid(row=0, column=0, padx=5)
        ttk.Button(botones, text="🔲 Gauss-Jordan", style='Primary.TButton',
                  command=lambda: self.resolver_lineal('gauss_jordan')).grid(row=0, column=1, padx=5)
        ttk.Button(botones, text="🔄 Jacobi", style='Success.TButton',
                  command=lambda: self.resolver_lineal('jacobi')).grid(row=0, column=2, padx=5)
        ttk.Button(botones, text="⚡ Gauss-Seidel", style='Success.TButton',
                  command=lambda: self.resolver_lineal('gauss_seidel')).grid(row=0, column=3, padx=5)
        
        # Resultado
        result_card = ttk.LabelFrame(container, text="📋 Solución",
                                    style='Card.TLabelframe', padding=15)
        result_card.pack(fill='both', expand=True)
        
        self.result_lin = scrolledtext.ScrolledText(result_card, height=12,
                                                    font=('Consolas', 10), bg='#F8F9FA')
        self.result_lin.pack(fill='both', expand=True)
    
    def crear_pestaña_biseccion_secante(self):
        frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(frame, text="🎯 BISECCIÓN Y SECANTE")
        
        container = tk.Frame(frame, bg=COLOR_BG)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(container, text="Métodos Numéricos", font=('Segoe UI', 18, 'bold'),
                bg=COLOR_BG, fg=COLOR_PRIMARY).pack(anchor='w', pady=(0, 20))
        
        # Función
        func_card = ttk.LabelFrame(container, text="📝 Función", style='Card.TLabelframe', padding=20)
        func_card.pack(fill='x', pady=(0, 15))
        
        tk.Label(func_card, text="f(x) = 0  (usar 'x' como variable)",
                font=('Segoe UI', 11, 'bold'), bg=COLOR_CARD).pack(anchor='w')
        self.funcion = tk.Entry(func_card, font=('Consolas', 12))
        self.funcion.pack(fill='x', ipady=8, pady=5)
        self.funcion.insert(0, "x**3 - x - 2")
        
        # Parámetros
        params_card = ttk.LabelFrame(container, text="⚙️ Parámetros",
                                    style='Card.TLabelframe', padding=20)
        params_card.pack(fill='x', pady=(0, 15))
        
        params = tk.Frame(params_card, bg=COLOR_CARD)
        params.pack()
        
        tk.Label(params, text="a:", bg=COLOR_CARD).grid(row=0, column=0, padx=5)
        self.a_entry = tk.Entry(params, width=10, font=('Consolas', 11))
        self.a_entry.grid(row=0, column=1)
        self.a_entry.insert(0, "1.0")
        
        tk.Label(params, text="b:", bg=COLOR_CARD).grid(row=0, column=2, padx=5)
        self.b_entry = tk.Entry(params, width=10, font=('Consolas', 11))
        self.b_entry.grid(row=0, column=3)
        self.b_entry.insert(0, "2.0")
        
        tk.Label(params, text="tol:", bg=COLOR_CARD).grid(row=0, column=4, padx=5)
        self.tol_entry = tk.Entry(params, width=10, font=('Consolas', 11))
        self.tol_entry.grid(row=0, column=5)
        self.tol_entry.insert(0, "1e-8")
        
        # Botones
        metodos_card = ttk.LabelFrame(container, text="🔧 Métodos",
                                     style='Card.TLabelframe', padding=20)
        metodos_card.pack(fill='x', pady=(0, 15))
        
        botones = tk.Frame(metodos_card, bg=COLOR_CARD)
        botones.pack()
        
        ttk.Button(botones, text="📊 Bisección", style='Primary.TButton',
                  command=lambda: self.resolver_ec('biseccion')).pack(side='left', padx=10)
        ttk.Button(botones, text="📈 Secante", style='Primary.TButton',
                  command=lambda: self.resolver_ec('secante')).pack(side='left', padx=10)
        
        # Resultado
        result_card = ttk.LabelFrame(container, text="📋 Resultado",
                                    style='Card.TLabelframe', padding=15)
        result_card.pack(fill='both', expand=True)
        
        self.result_ec = scrolledtext.ScrolledText(result_card, height=12,
                                                   font=('Consolas', 10), bg='#F8F9FA')
        self.result_ec.pack(fill='both', expand=True)
    
    def crear_pestaña_sistemas_no_lineales(self):
        frame = tk.Frame(self.notebook, bg=COLOR_BG)
        self.notebook.add(frame, text="🌐 SISTEMAS NO LINEALES")
        
        container = tk.Frame(frame, bg=COLOR_BG)
        container.pack(fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(container, text="Sistemas No Lineales (fsolve)",
                font=('Segoe UI', 18, 'bold'), bg=COLOR_BG, fg=COLOR_PRIMARY).pack(
                anchor='w', pady=(0, 20))
        
        # Ecuaciones
        ec_card = ttk.LabelFrame(container, text="📝 Ecuaciones",
                                style='Card.TLabelframe', padding=20)
        ec_card.pack(fill='x', pady=(0, 15))
        
        tk.Label(ec_card, text="f₁(x,y) = 0", font=('Segoe UI', 10, 'bold'),
                bg=COLOR_CARD).pack(anchor='w')
        self.ec1 = tk.Entry(ec_card, font=('Consolas', 11))
        self.ec1.pack(fill='x', ipady=6, pady=2)
        self.ec1.insert(0, "x**2 + y**2 - 4")
        
        tk.Label(ec_card, text="f₂(x,y) = 0", font=('Segoe UI', 10, 'bold'),
                bg=COLOR_CARD).pack(anchor='w', pady=(10, 0))
        self.ec2 = tk.Entry(ec_card, font=('Consolas', 11))
        self.ec2.pack(fill='x', ipady=6, pady=2)
        self.ec2.insert(0, "exp(x) + y - 1")
        
        # Valores iniciales
        valores = tk.Frame(ec_card, bg=COLOR_CARD)
        valores.pack(fill='x', pady=(10, 0))
        
        tk.Label(valores, text="x₀:", bg=COLOR_CARD).grid(row=0, column=0, padx=5)
        self.x0 = tk.Entry(valores, width=10, font=('Consolas', 11))
        self.x0.grid(row=0, column=1)
        self.x0.insert(0, "0.5")
        
        tk.Label(valores, text="y₀:", bg=COLOR_CARD).grid(row=0, column=2, padx=5)
        self.y0 = tk.Entry(valores, width=10, font=('Consolas', 11))
        self.y0.grid(row=0, column=3)
        self.y0.insert(0, "0.5")
        
        ttk.Button(ec_card, text="🚀 Resolver", style='Primary.TButton',
                  command=self.resolver_no_lineal).pack(pady=(15, 0))
        
        # Ejemplos
        ej_card = ttk.LabelFrame(container, text="📚 Ejemplos", style='Card.TLabelframe', padding=15)
        ej_card.pack(fill='x', pady=(0, 15))
        
        botones = tk.Frame(ej_card, bg=COLOR_CARD)
        botones.pack()
        
        ttk.Button(botones, text="Ejemplo 1", command=lambda: self.cargar_ej(1)).pack(
            side='left', padx=5)
        ttk.Button(botones, text="Ejemplo 2", command=lambda: self.cargar_ej(2)).pack(
            side='left', padx=5)
        
        # Resultado
        result_card = ttk.LabelFrame(container, text="📋 Solución",
                                    style='Card.TLabelframe', padding=15)
        result_card.pack(fill='both', expand=True)
        
        self.result_nl = scrolledtext.ScrolledText(result_card, height=10,
                                                   font=('Consolas', 10), bg='#F8F9FA')
        self.result_nl.pack(fill='both', expand=True)
    
    # ==================== OPERACIONES ====================
    
    def op_matriz(self, op):
        try:
            A = alg.validar_matriz(self.matriz_a.get('1.0', tk.END))
            B = alg.validar_matriz(self.matriz_b.get('1.0', tk.END))
            
            texto = f"{'='*60}\n  {op.upper()}\n{'='*60}\n\n"
            
            if op == 'suma':
                res = alg.sumar_matrices(A, B)
                texto += f"Resultado:\n{alg.formatear_matriz(res)}"
            elif op == 'mult':
                res = alg.multiplicar_matrices(A, B)
                texto += f"Resultado:\n{alg.formatear_matriz(res)}"
            elif op == 'det':
                res = alg.determinante_matriz(A)
                texto += f"Determinante = {res:.8f}"
            elif op == 'inv':
                res = alg.inversa_matriz(A)
                texto += f"Inversa:\n{alg.formatear_matriz(res)}"
            
            self.result_mat.delete('1.0', tk.END)
            self.result_mat.insert('1.0', texto)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def resolver_lineal(self, metodo):
        try:
            matriz = alg.validar_matriz(self.sistema.get('1.0', tk.END))
            A = [fila[:-1] for fila in matriz]
            b = [fila[-1] for fila in matriz]
            
            texto = f"{'='*60}\n  {metodo.upper()}\n{'='*60}\n\n"
            
            if metodo == 'gauss':
                x = alg.gauss_elimination(A, b)
            elif metodo == 'gauss_jordan':
                x = alg.gauss_jordan(A, b)
            elif metodo == 'jacobi':
                x = alg.jacobi(A, b)
            elif metodo == 'gauss_seidel':
                x = alg.gauss_seidel(A, b)
            
            texto += "SOLUCIÓN:\n" + "-"*60 + "\n"
            for i, val in enumerate(x):
                texto += f"  x{i+1} = {val:.10f}\n"
            
            self.result_lin.delete('1.0', tk.END)
            self.result_lin.insert('1.0', texto)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def resolver_ec(self, metodo):
        try:
            expr = self.funcion.get().strip()
            a = float(self.a_entry.get())
            b = float(self.b_entry.get())
            tol = float(self.tol_entry.get())
            
            func = alg.crear_funcion(expr)
            
            texto = f"{'='*60}\n  {metodo.upper()}\n{'='*60}\n\n"
            texto += f"Función: f(x) = {expr}\n"
            texto += f"Intervalo: [{a}, {b}]\n"
            texto += f"Tolerancia: {tol}\n\n"
            
            if metodo == 'biseccion':
                rows = alg.bisection_iterations(func, a, b, tol)
                texto += alg.formatear_iteraciones_biseccion(rows)
                texto += f"\nRaíz = {rows[-1][3]:.10f}\n"
                texto += f"Iteraciones = {rows[-1][0]}\n"
            elif metodo == 'secante':
                rows = alg.secant_iterations(func, a, b, tol)
                texto += alg.formatear_iteraciones_secante(rows)
                texto += f"\nRaíz = {rows[-1][3]:.10f}\n"
                texto += f"Iteraciones = {rows[-1][0]}\n"
            
            self.result_ec.delete('1.0', tk.END)
            self.result_ec.insert('1.0', texto)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def resolver_no_lineal(self):
        try:
            expr1 = self.ec1.get().strip()
            expr2 = self.ec2.get().strip()
            x0_val = float(self.x0.get())
            y0_val = float(self.y0.get())
            
            sol = alg.resolver_sistema_nolineal(expr1, expr2, x0_val, y0_val)
            
            texto = f"{'='*60}\n  SISTEMA NO LINEAL\n{'='*60}\n\n"
            texto += f"f₁(x,y) = {expr1} = 0\n"
            texto += f"f₂(x,y) = {expr2} = 0\n\n"
            texto += f"Valores iniciales: ({x0_val}, {y0_val})\n\n"
            texto += f"SOLUCIÓN:\n" + "-"*60 + "\n"
            texto += f"  x = {sol[0]:.10f}\n"
            texto += f"  y = {sol[1]:.10f}\n"
            
            self.result_nl.delete('1.0', tk.END)
            self.result_nl.insert('1.0', texto)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def cargar_ej(self, num):
        if num == 1:
            self.ec1.delete(0, tk.END)
            self.ec1.insert(0, "x**2 + y**2 - 4")
            self.ec2.delete(0, tk.END)
            self.ec2.insert(0, "exp(x) + y - 1")
            self.x0.delete(0, tk.END)
            self.x0.insert(0, "0.5")
            self.y0.delete(0, tk.END)
            self.y0.insert(0, "0.5")
            messagebox.showinfo("✅", "Ejemplo 1 cargado")
        elif num == 2:
            self.ec1.delete(0, tk.END)
            self.ec1.insert(0, "sin(x) + y**2 - 1")
            self.ec2.delete(0, tk.END)
            self.ec2.insert(0, "x**2 + y - 2")
            self.x0.delete(0, tk.END)
            self.x0.insert(0, "1")
            self.y0.delete(0, tk.END)
            self.y0.insert(0, "1")
            messagebox.showinfo("✅", "Ejemplo 2 cargado")

def main():
    root = tk.Tk()
    app = CalculadoraMatematica(root)
    
    # Centrar ventana
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()