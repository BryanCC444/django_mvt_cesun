import customtkinter as ctk
import requests
from tkinter import ttk

# Configuración inicial
ctk.set_appearance_mode("dark")   # "light" o "dark"
ctk.set_default_color_theme("blue")

def cargar_datos():
    for row in tabla.get_children():
        tabla.delete(row)  # limpiar tabla antes de cargar
    try:
        respuesta = requests.get("http://127.0.0.1:8000/api/productos/")
        datos = respuesta.json()
        if datos:
            for p in datos:
                tabla.insert("", "end", values=(p["id"], p["nombre"], p["precio"]))
        else:
            tabla.insert("", "end", values=("—", "No hay productos", "—"))
    except Exception as e:
        tabla.insert("", "end", values=("Error", str(e), "—"))

# Ventana principal
ventana = ctk.CTk()
ventana.title("Cliente Django MVT")
ventana.geometry("600x400")

# Título
titulo = ctk.CTkLabel(ventana, text="📦 Lista de Productos", font=("Arial", 20, "bold"))
titulo.pack(pady=20)

# Botón
btn_cargar = ctk.CTkButton(ventana, text="Cargar Productos", command=cargar_datos)
btn_cargar.pack(pady=10)

# Tabla
frame_tabla = ctk.CTkFrame(ventana)
frame_tabla.pack(pady=20, fill="both", expand=True)

tabla = ttk.Treeview(frame_tabla, columns=("ID", "Nombre", "Precio"), show="headings")
tabla.heading("ID", text="ID")
tabla.heading("Nombre", text="Nombre")
tabla.heading("Precio", text="Precio")
tabla.pack(fill="both", expand=True)

ventana.mainloop()
