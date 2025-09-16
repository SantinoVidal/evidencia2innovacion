import tkinter as tk
from tkinter import messagebox
from contacto import ContactoDB

# Crear la base de datos de contactos
db = ContactoDB()

# --- Funciones ---

def agregar_contacto():
    """Agregar un contacto nuevo usando los datos de los campos"""
    db.agregar(entry_nombre.get(), entry_apellido.get(), entry_telefono.get(), entry_email.get())
    listar_contactos()
    messagebox.showinfo("Éxito", "Contacto agregado correctamente")

def eliminar_contacto():
    """Eliminar el contacto usando el ID"""
    try:
        contacto_id = int(entry_id.get())
        db.eliminar(contacto_id)
        listar_contactos()
        messagebox.showinfo("Éxito", f"Contacto con ID {contacto_id} eliminado")
    except:
        messagebox.showerror("Error", "ID inválido")

def modificar_contacto():
    """Modificar el contacto seleccionado.
    Solo se actualizan los campos que tengan datos."""
    try:
        contacto_id = int(entry_id.get())
        exito = db.modificar(
            contacto_id,
            nombre=entry_nombre.get() or None,
            apellido=entry_apellido.get() or None,
            telefono=entry_telefono.get() or None,
            email=entry_email.get() or None
        )
        if exito:
            listar_contactos()
            messagebox.showinfo("Éxito", f"Contacto con ID {contacto_id} modificado")
        else:
            messagebox.showerror("Error", "Contacto no encontrado")
    except:
        messagebox.showerror("Error", "ID inválido")

def listar_contactos():
    """Mostrar todos los contactos en la lista de la ventana"""
    lista.delete(0, tk.END)
    contactos = db.listar()
    if contactos:
        for c in contactos:
            # Mostramos todos los datos separados por |
            lista.insert(tk.END, f"{c[0]}|{c[1]}|{c[2]}|{c[3]}|{c[4]}")
    else:
        lista.insert(tk.END, "No hay contactos")

def seleccionar_contacto(event):
    """Al hacer doble clic sobre un contacto, llenar los campos con sus datos"""
    seleccion = lista.get(lista.curselection())
    if seleccion != "No hay contactos":
        datos = seleccion.split("|")
        entry_id.delete(0, tk.END)
        entry_id.insert(0, datos[0])
        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, datos[1])
        entry_apellido.delete(0, tk.END)
        entry_apellido.insert(0, datos[2])
        entry_telefono.delete(0, tk.END)
        entry_telefono.insert(0, datos[3])
        entry_email.delete(0, tk.END)
        entry_email.insert(0, datos[4])

def vaciar_campos():
    """Vacía todos los campos de entrada"""
    entry_id.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_apellido.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_email.delete(0, tk.END)


# --- Interfaz Gráfica ---

ventana = tk.Tk()
ventana.title("Gestión de Contactos")

# Campos de entrada
tk.Label(ventana, text="ID").grid(row=0, column=0)
entry_id = tk.Entry(ventana)
entry_id.grid(row=0, column=1)

tk.Label(ventana, text="Nombre").grid(row=1, column=0)
entry_nombre = tk.Entry(ventana)
entry_nombre.grid(row=1, column=1)

tk.Label(ventana, text="Apellido").grid(row=2, column=0)
entry_apellido = tk.Entry(ventana)
entry_apellido.grid(row=2, column=1)

tk.Label(ventana, text="Teléfono").grid(row=3, column=0)
entry_telefono = tk.Entry(ventana)
entry_telefono.grid(row=3, column=1)

tk.Label(ventana, text="Email").grid(row=4, column=0)
entry_email = tk.Entry(ventana)
entry_email.grid(row=4, column=1)

# Botones
tk.Button(ventana, text="Agregar", command=agregar_contacto).grid(row=5, column=0)
tk.Button(ventana, text="Eliminar", command=eliminar_contacto).grid(row=5, column=1)
tk.Button(ventana, text="Modificar", command=modificar_contacto).grid(row=6, column=0)
tk.Button(ventana, text="Listar", command=listar_contactos).grid(row=6, column=1)
tk.Button(ventana, text="Vaciar Campos", command=vaciar_campos).grid(row=6, column=2)

# Lista de contactos
lista = tk.Listbox(ventana, width=60)
lista.grid(row=7, column=0, columnspan=2)
lista.bind("<Double-Button-1>", seleccionar_contacto)  # doble clic para autocompletar campos

# Mostrar contactos al iniciar
listar_contactos()

ventana.mainloop()