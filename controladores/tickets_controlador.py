from modelos.ticket import Ticket

def prioridad_valor(ticket: Ticket) -> int:
    if ticket.prioridad == "ALTA":
        return 1
    if ticket.prioridad == "MEDIA":
        return 2
    return 3  # BAJA

class ControladorTickets:
    def __init__(self):
        self.tickets: list[Ticket] = []

    def crear_ticket(self, controlador_usuarios):
        print()
        try:
            id_raw = input("Ingrese ID del ticket: ").strip()
            id_ = int(id_raw)
            if any(t.id == id_ for t in self.tickets):
                print("Error: ya existe un ticket con ese ID.")
                return

            usuario_id_raw = input("Ingrese ID del usuario asociado: ").strip()
            usuario_id = int(usuario_id_raw)
            if not controlador_usuarios.obtener_usuario_por_id(usuario_id):
                print("Error: no existe un usuario con ese ID.")
                return

            titulo = input("Ingrese título: ").strip()
            descripcion = input("Ingrese descripción (opcional): ").strip() or None
            prioridad = input("Ingrese prioridad (BAJA, MEDIA, ALTA): ").strip().upper() or "MEDIA"

            ticket = Ticket(id_, usuario_id, titulo, descripcion or None, prioridad)
            self.tickets.append(ticket)
            print("Ticket creado correctamente.")

        except ValueError as e:
            print(f"Error al crear ticket: {e}")

    def listar_tickets(self):
        print()
        if not self.tickets:
            print("No hay tickets registrados.")
            return

        encabezado = f"{ 'ID':<5}{'USUARIO_ID':<12}{'PRIORIDAD':<10}{'ESTADO':<15}{'TÍTULO':<30}"
        print('=' * len(encabezado))
        print(encabezado)
        print('-' * len(encabezado))

        tickets_ordenados = sorted(self.tickets, key=prioridad_valor)

        for t in tickets_ordenados:
            print(f"{t.id:<5}{t.usuario_id:<12}{t.prioridad:<10}{t.estado:<15}{t.titulo:<30}")
        print('=' * len(encabezado))
        print()

    def cambiar_estado_ticket(self):
        print()
        try:
            id_raw = input("Ingrese el ID del ticket a modificar: ").strip()
            id_ = int(id_raw)
            ticket = next((t for t in self.tickets if t.id == id_), None)
            if not ticket:
                print("No se encontró un ticket con ese ID.")
                return

            nuevo_estado = input("Nuevo estado (ABIERTO, EN PROGRESO, CERRADO): ").strip().upper()
            if nuevo_estado not in ("ABIERTO", "EN PROGRESO", "CERRADO"):
                print("Estado inválido.")
                return

            ticket.estado = nuevo_estado
            print("Estado actualizado correctamente.")

        except ValueError:
            print("Debe ingresar un número de ID válido.")

    def listar_tickets_por_estado(self):
        print()
        estado = input("Ingrese el estado (ABIERTO, EN PROGRESO, CERRADO): ").strip().upper()
        encontrados = []
        for t in self.tickets:
            if t.estado == estado:
                encontrados.append(t)

        if not encontrados:
            print(f"No hay tickets con estado {estado}.")
            return

        encabezado = f"{ 'ID':<5}{'USUARIO_ID':<12}{'PRIORIDAD':<10}{'ESTADO':<15}{'TÍTULO':<30}"
        print('=' * len(encabezado))
        print(f"Tickets en estado: {estado}")
        print('-' * len(encabezado))
        for t in encontrados:
            print(f"{t.id:<5}{t.usuario_id:<12}{t.prioridad:<10}{t.estado:<15}{t.titulo:<30}")
        print('=' * len(encabezado))
        print()
