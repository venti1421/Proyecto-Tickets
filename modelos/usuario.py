class Usuario:
    def __init__(self, id_: int, nombre: str, correo: str, telefono: str | None = None) -> None:
        if not isinstance(id_, int) or id_ <= 0:
            raise ValueError("El ID debe ser un entero positivo.")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if not isinstance(correo, str) or "@" not in correo:
            raise ValueError("Correo inválido.")
        if telefono is not None:
            telefono_str = str(telefono)
            if not telefono_str.isdigit() or not 7 <= len(telefono_str) <= 15:
                raise ValueError("El teléfono debe tener entre 7 y 15 dígitos numéricos.")

        self.id = id_
        self.nombre = nombre.strip()
        self.correo = correo.strip()
        self.telefono = telefono if telefono is None else str(telefono)
