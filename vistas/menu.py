from controladores.usuarios_controlador import ControladorUsuarios
from controladores.tickets_controlador import ControladorTickets

def mostrar_menu_principal():
    controlador_usuarios = ControladorUsuarios()
    controlador_tickets = ControladorTickets()

    while True:
        print()
        print('=' * 70)
        print(' PROYECTO TICKETS '.center(70))
        print('=' * 70)
        print('1. Listar usuarios')
        print('2. Crear usuario')
        print('3. Listar tickets')
        print('4. Crear ticket')
        print('5. Cambiar estado de ticket')
        print('6. Listar tickets por estado')
        print('7. Salir')
        print('=' * 70)
        opcion = input('Seleccione una opción: ').strip()

        if opcion == '1':
            controlador_usuarios.listar_usuarios()
        elif opcion == '2':
            controlador_usuarios.crear_usuario()
        elif opcion == '3':
            controlador_tickets.listar_tickets()
        elif opcion == '4':
            controlador_tickets.crear_ticket(controlador_usuarios)
        elif opcion == '5':
            controlador_tickets.cambiar_estado_ticket()
        elif opcion == '6':
            controlador_tickets.listar_tickets_por_estado()
        elif opcion == '7':
            print('Saliendo...')
            break
        else:
            print('Opción no válida. Intente de nuevo.')

if __name__ == '__main__':
    mostrar_menu_principal()
