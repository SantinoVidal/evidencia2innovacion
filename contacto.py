import sqlite3

class ContactoDB:
    """
    Clase para manejar la base de datos de contactos.
    Permite agregar, eliminar, modificar y listar contactos.
    """

    def __init__(self, db_name="contactos.db"):
        # Conecta la base de datos
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

        # Crear la tabla contactos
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
        """Agregar un nuevo contacto"""
        self.cursor.execute(
            "INSERT INTO contactos (nombre, apellido, telefono, email) VALUES (?, ?, ?, ?)",
            (nombre, apellido, telefono, email)
        )
        self.conn.commit()

    def eliminar(self, contacto_id):
        """Eliminar un contacto por su ID. Devuelve True si existía, False si no."""
        self.cursor.execute("SELECT * FROM contactos WHERE id=?", (contacto_id,))
        if not self.cursor.fetchone():
            return False  # No existe el contacto
        self.cursor.execute("DELETE FROM contactos WHERE id=?", (contacto_id,))
        self.conn.commit()
        return True

    def modificar(self, contacto_id, nombre=None, apellido=None, telefono=None, email=None):
        """
        Modificar un contacto existente.
        Solo actualiza los campos que se pasan; los demás permanecen igual.
        """
        self.cursor.execute("SELECT * FROM contactos WHERE id=?", (contacto_id,))
        contacto = self.cursor.fetchone()
        if not contacto:
            return False  # No existe el contacto

        # Mantener valores actuales si no se proporciona uno nuevo
        nombre = nombre if nombre else contacto[1]
        apellido = apellido if apellido else contacto[2]
        telefono = telefono if telefono else contacto[3]
        email = email if email else contacto[4]

        self.cursor.execute(
            "UPDATE contactos SET nombre=?, apellido=?, telefono=?, email=? WHERE id=?",
            (nombre, apellido, telefono, email, contacto_id)
        )
        self.conn.commit()
        return True

    def listar(self):
        """Listar todos los contactos"""
        self.cursor.execute("SELECT * FROM contactos")
        return self.cursor.fetchall()