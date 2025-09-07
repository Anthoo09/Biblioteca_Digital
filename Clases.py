# ==========================
# Sistema de Gestión de Biblioteca Digital
# ==========================

# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Autor y título se almacenan como tupla inmutable
        self.info = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"[{self.isbn}] {self.info[0]} - {self.info[1]} ({self.categoria})"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, user_id):
        self.nombre = nombre
        self.user_id = user_id
        self.libros_prestados = []  # lista de libros prestados

    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.user_id})"

    def listar_libros_prestados(self):
        if not self.libros_prestados:
            return "No tiene libros prestados."
        return "\n".join(str(libro) for libro in self.libros_prestados)


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = {}  # diccionario {isbn: Libro}
        self.usuarios = {}  # diccionario {id: Usuario}
        self.ids_usuarios = set()  # conjunto para IDs únicos

    # --- Gestión de libros ---
    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            print(f"⚠️ El libro con ISBN {libro.isbn} ya está registrado.")
        else:
            self.libros[libro.isbn] = libro
            print(f"✅ Libro agregado: {libro}")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print(f"❌ Libro eliminado: {eliminado}")
        else:
            print(f"⚠️ No existe un libro con ISBN {isbn}.")

    # --- Gestión de usuarios ---
    def registrar_usuario(self, usuario):
        if usuario.user_id in self.ids_usuarios:
            print(f"⚠️ El usuario con ID {usuario.user_id} ya está registrado.")
        else:
            self.usuarios[usuario.user_id] = usuario
            self.ids_usuarios.add(usuario.user_id)
            print(f"✅ Usuario registrado: {usuario}")

    def dar_baja_usuario(self, user_id):
        if user_id in self.usuarios:
            usuario = self.usuarios.pop(user_id)
            self.ids_usuarios.remove(user_id)
            print(f"❌ Usuario dado de baja: {usuario}")
        else:
            print(f"⚠️ No existe un usuario con ID {user_id}.")

    # --- Préstamos ---
    def prestar_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("⚠️ Usuario no registrado.")
            return
        if isbn not in self.libros:
            print("⚠️ Libro no disponible en la biblioteca.")
            return

        usuario = self.usuarios[user_id]
        libro = self.libros.pop(isbn)  # quitamos el libro de disponibles
        usuario.libros_prestados.append(libro)
        print(f"📚 Libro prestado: {libro} → {usuario.nombre}")

    def devolver_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("⚠️ Usuario no registrado.")
            return

        usuario = self.usuarios[user_id]
        libro_devuelto = None

        for libro in usuario.libros_prestados:
            if libro.isbn == isbn:
                libro_devuelto = libro
                break

        if libro_devuelto:
            usuario.libros_prestados.remove(libro_devuelto)
            self.libros[isbn] = libro_devuelto
            print(f"✅ Libro devuelto: {libro_devuelto}")
        else:
            print(f"⚠️ El usuario no tiene el libro con ISBN {isbn}.")

    # --- Búsqueda ---
    def buscar_libro(self, criterio, valor):
        resultados = []
        for libro in self.libros.values():
            if criterio == "titulo" and valor.lower() in libro.info[0].lower():
                resultados.append(libro)
            elif criterio == "autor" and valor.lower() in libro.info[1].lower():
                resultados.append(libro)
            elif criterio == "categoria" and valor.lower() == libro.categoria.lower():
                resultados.append(libro)

        if resultados:
            print("🔍 Resultados de búsqueda:")
            for l in resultados:
                print(" -", l)
        else:
            print("⚠️ No se encontraron libros con ese criterio.")


# ==========================
# PRUEBAS DEL SISTEMA
# ==========================

if __name__ == "__main__":
    # Crear biblioteca
    biblio = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "1111")
    libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "Fábula", "2222")
    libro3 = Libro("Python para Todos", "Raúl González", "Tecnología", "3333")

    # Agregar libros
    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)
    biblio.agregar_libro(libro3)

    # Registrar usuarios
    usuario1 = Usuario("Ana", "U01")
    usuario2 = Usuario("Carlos", "U02")
    biblio.registrar_usuario(usuario1)
    biblio.registrar_usuario(usuario2)

    # Prestar y devolver libros
    biblio.prestar_libro("U01", "1111")
    biblio.prestar_libro("U02", "2222")

    print("\n📌 Libros prestados a Ana:")
    print(usuario1.listar_libros_prestados())

    biblio.devolver_libro("U01", "1111")

    # Buscar libros
    print("\n🔍 Buscando por categoría 'Novela':")
    biblio.buscar_libro("categoria", "Novela")
