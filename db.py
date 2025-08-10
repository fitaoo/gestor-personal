import sqlite3
from notificaciones import enviar_notificacion
from datetime import date


# ---------- INSERTAR TAREA ----------
def insertar_tarea(titulo, descripcion, fecha, prioridad):
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO datos (titulo, descripcion, fecha, prioridad) VALUES (?, ?, ?, ?)",
        (titulo, descripcion, fecha, prioridad)
    )
    conn.commit()

    # Telegram
    mensaje = f"📝 Nueva tarea agregada:\n📌 *{titulo}*\n📅 {fecha} | 🔺 Prioridad: {prioridad}"
    enviar_notificacion(mensaje)

    conn.close()

# ---------- OBTENER DATOS PARA MODIFICAR ----------
def obtener_datos():
    conn = sqlite3.connect("info.db")  # Asegúrate de usar la misma base si los datos están ahí
    cursor = conn.cursor()
    cursor.execute("SELECT id, titulo, descripcion, fecha, prioridad FROM datos")
    resultados = cursor.fetchall()
    conn.close()
    return resultados

###PARA BORRAR####
def eliminar_tarea(id_tarea):
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM datos WHERE id = ?", (id_tarea,))
    conn.commit()
    conn.close()

# ---------- ACTUALIZAR TAREA ----------
def actualizar_tarea(id_tarea, nuevo_titulo, nueva_descripcion, nueva_fecha, nueva_prioridad):
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE datos SET titulo = ?, descripcion = ?, fecha = ?, prioridad = ? WHERE id = ?",
        (nuevo_titulo, nueva_descripcion, nueva_fecha, nueva_prioridad, id_tarea)
    )
    conn.commit()
    conn.close()

#####NOTIFACIONES AL TLEFONO~#######
def notificar_tareas_del_dia():
    hoy = date.today().isoformat()  # formato 'YYYY-MM-DD'
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()

    cursor.execute("SELECT titulo, descripcion, prioridad FROM datos WHERE fecha = ? AND prioridad != 'completado'", (hoy,))
    tareas = cursor.fetchall()
    conn.close()

    if tareas:
        mensaje = f"📅 Tareas pendientes para hoy ({hoy}):\n"
        for titulo, descripcion, prioridad in tareas:
            mensaje += f"🔹 *{titulo}* ({prioridad})\n🗒️ {descripcion}\n\n"
        enviar_notificacion(mensaje)

#####LOGIN######################
def validar_credenciales(usuario, contrasena):
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE user = ? AND pass = ?", (usuario, contrasena))
    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None

# ---------- CONTAR TAREAS DE HOY ----------
def contar_tareas_hoy():
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    hoy = date.today().isoformat()
    cursor.execute("SELECT COUNT(*) FROM datos WHERE fecha = ?", (hoy,))
    resultado = cursor.fetchone()[0]
    conn.close()
    return resultado

# ---------- CONTAR TODAS LAS TAREAS ----------
def contar_todas_las_tareas():
    conn = sqlite3.connect("info.db")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM datos")
    resultado = cursor.fetchone()[0]
    conn.close()
    return resultado
