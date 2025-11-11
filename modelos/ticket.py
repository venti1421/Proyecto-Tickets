class Ticket:
    def __init__(self, id_: int, usuario_id: int, titulo: str, descripcion: str | None = None,
                 prioridad: str = "MEDIA", estado: str = "ABIERTO") -> None:
        if not isinstance(id_, int) or id_ <= 0:
            raise ValueError("El ID debe ser un entero positivo.")
        if not isinstance(usuario_id, int) or usuario_id <= 0:
            raise ValueError("El id de usuario debe ser un entero positivo.")
        if not isinstance(titulo, str) or not titulo.strip():
            raise ValueError("El título no puede estar vacío.")

        prioridades_validas = ("BAJA", "MEDIA", "ALTA")
        if prioridad not in prioridades_validas:
            raise ValueError(f"Prioridad inválida. Debe ser una de {prioridades_validas}.")

        estados_validos = ("ABIERTO", "EN PROGRESO", "CERRADO")
        if estado not in estados_validos:
            raise ValueError(f"Estado inválido. Debe ser uno de {estados_validos}.")

        self.id = id_
        self.usuario_id = usuario_id
        self.titulo = titulo.strip()
        self.descripcion = descripcion.strip() if descripcion else None
        self.prioridad = prioridad
        self.estado = estado
