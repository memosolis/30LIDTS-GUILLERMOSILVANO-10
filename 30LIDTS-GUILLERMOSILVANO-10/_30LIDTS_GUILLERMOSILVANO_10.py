import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def limpiarTreeview(tree):
    for item in tree.get_children():
        tree.delete(item)

def buscar():
    valor = entry_parametro.get()
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="actividad10"
        )
        cursor = conexion.cursor()
        consulta = """
            SELECT id AS ID, nombre AS Nombres, correo AS Correo
            FROM usuarios
            WHERE nombre LIKE %s OR correo LIKE %s
            ORDER BY id DESC
        """
        cursor.execute(consulta, (f"%{valor}%", f"%{valor}%"))
        filas = cursor.fetchall()
        limpiarTreeview(tree)
        for fila in filas:
            tree.insert("", tk.END, values=fila)
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conexion.close()

ventana = tk.Tk()
ventana.title("Actividad 10 - DataGridView con Python")
ventana.geometry("600x400")

tk.Label(ventana, text="Parametro:").pack(pady=5)
entry_parametro = tk.Entry(ventana, width=40)
entry_parametro.pack()

tk.Button(ventana, text="Buscar", command=buscar).pack(pady=5)

tree = ttk.Treeview(ventana, columns=("ID", "Nombre", "Correo"), show="headings")
tree.heading("ID", text="ID")
tree.heading("Nombre", text="Nombre")
tree.heading("Correo", text="Correo")
tree.pack(expand=True, fill="both")

ventana.mainloop()

