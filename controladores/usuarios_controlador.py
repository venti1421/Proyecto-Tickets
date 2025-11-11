from modelos.usuario import Usuario

class ControladorUsuarios:
    def __init__(self):
        self.usuarios: list[Usuario] = []

    def crear_usuario(self):
        print()
        try:
            id_raw = input("Ingrese ID del usuario: ").strip()
            id_ = int(id_raw)
            if any(u.id == id_ for u in self.usuarios):
                print("Error: ya existe un usuario con ese ID.")
                return

            nombre = input("Ingrese nombre: ").strip()
            correo = input("Ingrese correo: ").strip()
            telefono = input("Ingrese teléfono (opcional): ").strip() or None

            usuario = Usuario(id_, nombre, correo, telefono)
            self.usuarios.append(usuario)
            print("Usuario creado correctamente.")

        except ValueError as e:
            print(f"Error al crear usuario: {e}")

    def listar_usuarios(self):
        print()
        if not self.usuarios:
            print("No hay usuarios registrados.")
            return

        encabezado = f"{ 'ID':<5}{'NOMBRE':<25}{'CORREO':<30}{'TELÉFONO':<15}"
        print('=' * len(encabezado))
        print(encabezado)
        print('-' * len(encabezado))
        for u in self.usuarios:
            print(f"{u.id:<5}{u.nombre:<25}{u.correo:<30}{u.telefono or '-':<15}")
        print('=' * len(encabezado))
        print()

    def obtener_usuario_por_id(self, usuario_id: int):
        for u in self.usuarios:
            if u.id == usuario_id:
                return u
        return None
