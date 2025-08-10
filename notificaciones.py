import requests

def enviar_notificacion(mensaje):
    token = "7950136671:AAHvB_zbZyfAl6zNub0yZuggkyTcyejYFXc"
    chat_id = "1714967815"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    params = {"chat_id": chat_id, "text": mensaje}
    try:
        response = requests.get(url, params=params)
        return response.status_code == 200
    except Exception as e:
        print(f"Error al enviar la notificación: {e}")
        return False
