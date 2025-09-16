import tkinter as tk
from tkinter import messagebox
from contacto import ContactoDB

# --- Crear la base de datos ---
db = ContactoDB()

# --- Agregar contactos de ejemplo solo si no existen ---
ejemplos = [
    ("Santino", "Vidal", "123456789", "santividalg24@gmail.com"),
    ("María", "González", "987654321", "mariagonzales@gmail.com"),
    ("Pedro", "Rosas", "555123456", "pedrorosas@gmail.com")
]

for nombre, apellido, telefono, email in ejemplos:
    # Verificar si ya existe un contacto con el mismo nombre y apellido
    existe = any(c[1] == nombre and c[2] == apellido for c in db.listar())
    if not existe:
        db.agregar(nombre, apellido, telefono, email)

# --- Funciones --- 

def agregar_contacto():
    """Agregar un contacto nuevo usando los datos de los campos"""
    nombre = entry_nombre.get()
    apellido = entry_apellido.get()
    telefono = entry_telefono.get()
    email = entry_email.get()
    
    if nombre and apellido:
        db.agregar(nombre, apellido, telefono, email)
        listar_contactos()
        vaciar_campos()
        messagebox.showinfo("Éxito", "Contacto agregado correctamente")
    else:
        messagebox.showerror("Error", "El nombre y apellido son obligatorios")

def eliminar_contacto():
    """Eliminar un contacto usando el ID"""
    try:
        contacto_id = int(entry_id.get())
        if db.eliminar(contacto_id):
            listar_contactos()
            vaciar_campos()
            messagebox.showinfo("Éxito", f"Contacto con ID {contacto_id} eliminado")
        else:
            messagebox.showerror("Error", "No se encontró el contacto")
    except:
        messagebox.showerror("Error", "ID inválido")

def modificar_contacto():
    """Modificar un contacto existente"""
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
            vaciar_campos()
            messagebox.showinfo("Éxito", f"Contacto con ID {contacto_id} modificado")
        else:
            messagebox.showerror("Error", "No se encontró el contacto")
    except:
        messagebox.showerror("Error", "ID inválido")

def listar_contactos():
    """Mostrar todos los contactos en la lista"""
    lista.delete(0, tk.END)
    contactos = db.listar()
    if contactos:
        for c in contactos:
            lista.insert(tk.END, f"{c[0]} | {c[1]} | {c[2]} | {c[3]} | {c[4]}")
    else:
        lista.insert(tk.END, "No hay contactos")

def seleccionar_contacto(event):
    """Al hacer doble clic sobre un contacto, llenar los campos"""
    try:
        seleccion = lista.get(lista.curselection())
        if seleccion != "No hay contactos":
            datos = seleccion.split("|")
            entry_id.delete(0, tk.END)
            entry_id.insert(0, datos[0].strip())
            entry_nombre.delete(0, tk.END)
            entry_nombre.insert(0, datos[1].strip())
            entry_apellido.delete(0, tk.END)
            entry_apellido.insert(0, datos[2].strip())
            entry_telefono.delete(0, tk.END)
            entry_telefono.insert(0, datos[3].strip())
            entry_email.delete(0, tk.END)
            entry_email.insert(0, datos[4].strip())
    except:
        pass

def vaciar_campos():
    """Vaciar todos los campos de entrada"""
    entry_id.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_apellido.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_email.delete(0, tk.END)


# --- Interfaz gráfica ---
ventana = tk.Tk()
ventana.title("Gestión de Contactos")

# Campos de entrada
labels = ["ID", "Nombre", "Apellido", "Teléfono", "Email"]
entries = []

for i, texto in enumerate(labels):
    tk.Label(ventana, text=texto).grid(row=i, column=0)
    entry = tk.Entry(ventana)
    entry.grid(row=i, column=1)
    entries.append(entry)

entry_id, entry_nombre, entry_apellido, entry_telefono, entry_email = entries

# Botones
tk.Button(ventana, text="Agregar", command=agregar_contacto).grid(row=5, column=0)
tk.Button(ventana, text="Eliminar", command=eliminar_contacto).grid(row=5, column=1)
tk.Button(ventana, text="Modificar", command=modificar_contacto).grid(row=6, column=0)
tk.Button(ventana, text="Listar", command=listar_contactos).grid(row=6, column=1)
tk.Button(ventana, text="Vaciar Campos", command=vaciar_campos).grid(row=6, column=2)

# Lista de contactos
lista = tk.Listbox(ventana, width=60)
lista.grid(row=7, column=0, columnspan=3)
lista.bind("<Double-Button-1>", seleccionar_contacto)

# --- Mostrar contactos al iniciar ---
listar_contactos()

ventana.mainloop()