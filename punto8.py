def gestor_configuraciones():
    # Diccionario inicial
    config = {"tema": "oscuro", "idioma": "es"}

    # Intentar obtener la clave 'fuente', si no existe devuelve 'Arial'
    fuente = config.get("fuente", "Arial")
    print("Fuente:", fuente)

    # Nuevas configuraciones
    nuevas_config = {"idioma": "en", "notificaciones": "activadas"}

    # Actualizar el diccionario original
    config.update(nuevas_config)
    print("Configuraciones actualizadas:", config)

# Llamar la función
gestor_configuraciones()
