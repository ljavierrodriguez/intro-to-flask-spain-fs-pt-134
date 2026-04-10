from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def main():
    return "Hola Mundo desde Flask"

@app.route('/api/saludar')
def saludar():
    return jsonify({"mensaje": "Hola en formato json"}), 200

# parametros en el url
@app.route('/api/saludar/<nombre>', methods=['GET'])
def saludar_con_nombre(nombre):
    return jsonify({ "saludo": f"Hola, {nombre}"}), 200

# parametros query
@app.route('/api/productos/<categoria>', methods=['GET'])
def productos_por_categoria(categoria):
    params = request.args
    limit = params.get('limit')
    order = params.get('order')
    
    return jsonify({ "productos_por": categoria, "limit": limit, "order": order }), 200

@app.route('/api/enviar-datos', methods=['POST', 'PUT'])
def recibir_datos():
    
    body = request.get_json() # dict
    print(body["nombre"])
    print(body["apellido"])
    
    nombre = request.json.get('nombre')
    apellido = request.json.get('apellido')
    print(nombre)
    print(apellido)
    
    return jsonify(body), 200

@app.route('/api/registro', methods=['POST', 'PUT'])
def registro():
    
    form = request.form
    print(form)
    print(form["nombre"])
    print(form["apellido"])
    
    files = request.files
    print(files)
    print(files["imagen"].filename)
    print(files["cv"].filename)
    
    return jsonify({"mensaje": "Datos recibidos"}), 200
    

@app.route('/api/metodos', methods=['GET', 'POST', 'PUT'])
def metodos():
    
    if request.method == 'GET':
        return jsonify({"method": 'GET'}), 200
    
    if request.method == 'POST':
        return jsonify({"method": 'POST'}), 200
    
    if request.method == 'PUT':
        return jsonify({"method": 'PUT'}), 200
    
    if request.method == 'DELETE':
        return jsonify({"method": 'DELETE'}), 200
    

if __name__ == '__main__':
    app.run(debug=True)