from flask import Flask, jsonify, request
from flask_cors import CORS  # Para el Ejercicio 1

app = Flask(__name__)
CORS(app)  # Habilita CORS para toda la aplicación (Ejercicio 1)

# --- BASE DE DATOS SIMULADA ---
tareas_db = [{"id": 1, "titulo": "Diseñar wireframes", "completada": False}]
inventario_db = [
    {"codigo": "P001", "nombre": "Teclado Mecánico", "stock": 15},
    {"codigo": "P002", "nombre": "Mouse Inalámbrico", "stock": 8}
]

# --- ENDPOINTS INICIALES ---

@app.route("/api/tareas", methods=["GET"])
def listar_tareas():
    return jsonify(tareas_db)

@app.route("/api/tareas/<int:tarea_id>", methods=["PATCH"])
def actualizar_tarea(tarea_id):
    datos = request.get_json()
    for tarea in tareas_db:
        if tarea["id"] == tarea_id:
            tarea.update(datos)
            return jsonify(tarea)
    return jsonify({"error": "Tarea no encontrada"}), 404

# --- EJERCICIO 2: ENDPOINT DE INVENTARIO ---

@app.route("/api/inventario/<string:codigo>", methods=["GET"])
def consultar_inventario(codigo):
    for producto in inventario_db:
        if producto["codigo"] == codigo:
            return jsonify(producto), 200
    return jsonify({"error": "Producto no encontrado en inventario"}), 404


# --- CLIENTE SIMULADO Y PRUEBAS ---

def cliente_frontend_simulado(cliente, metodo, url, **kwargs):
    # SIMULACIÓN ESTADO: LOADING
    print(f"\n[Frontend] Estado: LOADING -> Solicitando {url}...")
    
    respuesta = getattr(cliente, metodo)(url, **kwargs)
    
    # SIMULACIÓN ESTADO: ERROR
    if respuesta.status_code >= 400:
        print(f"[Frontend] Estado: ERROR ({respuesta.status_code}):", respuesta.get_json())
        return None
    
    # SIMULACIÓN ESTADO: DATA (ÉXITO)
    data = respuesta.get_json()
    print("[Frontend] Estado: DATA (Éxito):", data)
    return data


if __name__ == "__main__":
    cliente = app.test_client()

    print("=== PRUEBAS EJERCICIO 1 (CORS) ===")
    res_cors = cliente.get("/api/tareas")
    # Verificamos la presencia de la cabecera Access-Control-Allow-Origin
    origen_cors = res_cors.headers.get("Access-Control-Allow-Origin")
    print("Cabecera Access-Control-Allow-Origin presente:", origen_cors)

    print("\n=== PRUEBAS EJERCICIO 2 (Loading / Error / Data) ===")
    # 1. Prueba con código existente (P001)
    cliente_frontend_simulado(cliente, "get", "/api/inventario/P001")

    # 2. Prueba con código inexistente (P999)
    cliente_frontend_simulado(cliente, "get", "/api/inventario/P999")