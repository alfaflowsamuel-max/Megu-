historiales = {}

def obtener_historial(usuario):
    return historiales.get(usuario, [])


def agregar_mensaje(usuario_id, rol, contenido):
    historial = obtener_historial(usuario_id)
    mensaje = {
        "role": rol,
        "content": contenido
    }
    historial.append(mensaje)
    historiales[usuario_id] = historial
    return historial

#conserva los ultimos 100 mwnsajes por usuario
historiales[ususario_id] = historial[-100:] # type: ignore
 