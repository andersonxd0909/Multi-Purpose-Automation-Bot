from flask import Flask, jsonify, render_template
import string
import secrets

app = Flask(__name__)

# --- LA BASE DE DATOS CENTRALIZADA (ANONIMIZADA) ---
# He cambiado los nombres y las IPs por datos genéricos de prueba
db_seguridad = [
    {"id": 1, "evento": "Acceso Autorizado", "usuario": "Admin_Test", "ip": "127.0.0.1", "nivel": "INFO"},
    {"id": 2, "evento": "Intento de Intrusión", "usuario": "Anónimo", "ip": "192.0.2.1", "nivel": "WARNING"},
    {"id": 3, "evento": "ATAQUE DDOS DETECTADO", "usuario": "Nodo_Externo", "ip": "203.0.113.5", "nivel": "CRITICAL"}
]

# --- RUTAS DE LA API ---

@app.route('/')
def dashboard():
    """Muestra la interfaz principal"""
    return "<h1>Security Hub API</h1><p>El sistema está activo.</p>"

@app.route('/api/v1/logs', methods=['GET'])
def enviar_datos():
    """Punto de acceso para leer logs de seguridad de forma segura"""
    return jsonify({
        "nombre_sistema": "Generic Security Hub",
        "version": "1.0",
        "logs": db_seguridad
    })

@app.route('/api/v1/generar-llave', methods=['GET'])
def generar_llave():
    """Genera llaves criptográficas seguras"""
    caracteres = string.ascii_letters + string.digits
    # Genera una cadena de 32 caracteres altamente aleatoria
    llave = ''.join(secrets.choice(caracteres) for i in range(32))
    return jsonify({"llave_seguridad": llave})

if __name__ == '__main__':
    # El puerto 5000 es el estándar para pruebas locales de Flask
    print("🚀 API de Seguridad iniciada en http://127.0.0.1:5000")
    app.run(debug=True, port=5000)