import tkinter as tk
from tkinter import messagebox

from Calculadora import Calculadora

class CalculadoraGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculadora Básica")
        self.root.geometry("320x420")
        
        # Crear etiquetas y entradas
        
        tk.Label(self.root, text="Número 1:", font=("Arial", 12)).pack(pady=10)
        self.entry_num1 = tk.Entry(self.root, font=("Arial", 14), width=15, justify="center")
        self.entry_num1.pack()
        
        tk.Label(self.root, text="Número 2:", font=("Arial", 12)).pack(pady=10)
        self.entry_num2 = tk.Entry(self.root, font=("Arial", 14), width=15, justify="center")
        self.entry_num2.pack()
        
        # Crear botones para operaciones
        
        tk.Button(self.root, text="Sumar", width=15, font=("Arial", 12), command=self.sumar).pack(pady=8)
        tk.Button(self.root, text="Restar", width=15, font=("Arial", 12), command=self.restar).pack(pady=5)
        tk.Button(self.root, text="Multiplicar", width=15, font=("Arial", 12), command=self.multiplicar).pack(pady=5)
        tk.Button(self.root, text="Dividir", width=15, font=("Arial", 12), command=self.dividir).pack(pady=5)  
        
        # Crear etiquetas para mostrar resultados
        
        self.resultado_label = tk.Label(self.root, text="Resultado: ", font=("Arial", 14, "bold"))
        self.resultado_label.pack(pady=30)
        
        self.root.mainloop()
        
    def obtener_numeros(self):
        try:
            num1 = float(self.entry_num1.get())
            num2 = float(self.entry_num2.get())
            return num1, num2
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingrese números válidos.")
            return None, None
        
    # Métodos que llaman a los métodos de la clase Calculadora instanciándola en cada llamada
    
    def sumar(self):
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            calc =  Calculadora(num1, num2)
            resultado = calc.sumar()
            self.resultado_label.config(text=f"Resultado: {resultado}")
            
    def restar(self):
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            calc =  Calculadora(num1, num2)
            resultado = calc.restar()
            self.resultado_label.config(text=f"Resultado: {resultado}")
            
    def multiplicar(self):
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            calc =  Calculadora(num1, num2)
            resultado = calc.multiplicar()
            self.resultado_label.config(text=f"Resultado: {resultado}")
            
    def dividir(self):
        num1, num2 = self.obtener_numeros()
        if num1 is not None and num2 is not None:
            calc =  Calculadora(num1, num2)
            resultado = calc.dividir()
            self.resultado_label.config(text=f"Resultado: {resultado}")
            
if __name__ == "__main__":
    CalculadoraGUI()                                                         