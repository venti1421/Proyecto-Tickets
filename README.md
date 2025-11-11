PROYECTO TICKETS

Descripción
-----------
Aplicación de consola para gestionar usuarios y tickets de soporte.
Estructura modular: modelos / controladores / vistas.
salida con líneas para presentar listados.

ProyectoTickets/
├── modelos/
├── controladores/
├── vistas/
├── main.py
└── README.md


Requisitos técnicos
-------------------
- Python 3.11 o superior
- No usar librerías externas
- Ejecución en consola (terminal)

Ejecución
---------
1. Descomprimir el archivo ZIP y abrir la carpeta del proyecto.
2. Abrir terminal en la carpeta raíz (la que contiene main.py).
3. Ejecutar:
   python main.py
4. Seguir las opciones del menú.

Funcionalidades (resumen)
-------------------------
- Listar usuarios (formato tabular).
- Crear usuario (valida id único, correo y campos obligatorios).
- Listar tickets (formato tabular, orden por prioridad ALTA->MEDIA->BAJA).
- Crear ticket (valida id único y usuario existente; prioridad por defecto MEDIA).
- Cambiar estado de ticket (validar estado aceptado).
- Listar tickets por estado.
- Continúa operando hasta elegir 'Salir'.

Alcances y limitaciones
-----------------------
- Datos en memoria: se pierden al cerrar la aplicación.
- No hay persistencia (por diseño).
- Interfaz de consola sin librerías externas.
- Validaciones básicas implementadas según los requerimientos.

Criterios de aceptación
-----------------------
- El cambio de estado se refleja inmediatamente en los listados.
- Filtrado por estado muestra los tickets correspondientes.
- Mensajes de error claros sin interrumpir la ejecución.
- Salida legible con encabezados y columnas alineadas.
