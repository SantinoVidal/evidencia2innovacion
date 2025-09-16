import sqlite3

class ContactoDB:
    """
    Esta clase maneja la base de datos de contactos.
    Permite agregar, eliminar, modificar y listar contactos.
    """

    def __init__(self, db_name="contactos.db"):
        # Conecta o crea la base de datos
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

        # Crear la tabla de contactos si no existe
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS contactos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT,
                apellido TEXT,
                telefono TEXT,
                email TEXT
            )
        """)
        self.conn.commit()

    def agregar(self, nombre, apellido, telefono, email):
        """Agrega un nuevo contacto a la base de datos"""
        self.cursor.execute(
            "INSERT INTO contactos (nombre, apellido, telefono, email) VALUES (?, ?, ?, ?)",
            (nombre, apellido, telefono, email)
        )
        self.conn.commit()

    def eliminar(self, contacto_id):
        """Elimina un contacto por su ID"""
        self.cursor.execute("DELETE FROM contactos WHERE id=?", (contacto_id,))
        self.conn.commit()

    def modificar(self, contacto_id, nombre=None, apellido=None, telefono=None, email=None):
        """
        Modifica un contacto existente.
        Solo actualiza los campos que se pasan, los demás se mantienen igual.
        """
        # Traer los datos actuales
        self.cursor.execute("SELECT * FROM contactos WHERE id=?", (contacto_id,))
        contacto = self.cursor.fetchone()
        if not contacto:
            return False  # No existe el contacto

        # Si un campo está vacío, mantener el valor actual
        nombre = nombre if nombre else contacto[1]
        apellido = apellido if apellido else contacto[2]
        telefono = telefono if telefono else contacto[3]
        email = email if email else contacto[4]

        # Actualizar la base de datos
        self.cursor.execute(
            "UPDATE contactos SET nombre=?, apellido=?, telefono=?, email=? WHERE id=?",
            (nombre, apellido, telefono, email, contacto_id)
        )
        self.conn.commit()
        return True

    def listar(self):
        """Devuelve todos los contactos en la base de datos"""
        self.cursor.execute("SELECT * FROM contactos")
        return self.cursor.fetchall()