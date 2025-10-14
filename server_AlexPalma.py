# Alex Palma

from flask import Flask, jsonify, request  # Importa las clases y funciones necesarias de Flask
import time  # Importa la librería time para funciones relacionadas con el tiempo

# Se crea la instancia principal de la aplicación Flask
app = Flask(__name__)  # Crea una instancia de la clase Flask y la asigna a la variable 'app'

# Diccionario que simula una base de datos de usuarios
users_db = {  # Define un diccionario llamado 'users_db'
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},  # Asigna un usuario con id 1 y sus datos
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},  # Asigna un usuario con id 2 y sus datos
    3: {"id": 3, "name": "Charlie", "email": "charlie@example.com"}   # Asigna un usuario con id 3 y sus datos
}

@app.route('/api/users/<int:user_id>', methods=['GET'])  # Define una ruta para obtener un usuario por su ID usando el método GET
def get_user(user_id):  # Define la función 'get_user' que maneja la ruta
    """Endpoint síncrono para obtener información de un usuario"""  # Documentación de la función
    print(f"🔵 Servidor: Recibida petición para usuario {user_id}")  # Imprime un mensaje indicando que se recibió una petición

    # Simula procesamiento lento (2 segundos)
    time.sleep(2)  # Detiene la ejecución del programa por 2 segundos

    user = users_db.get(user_id)  # Busca el usuario en el diccionario 'users_db' por su ID
    if user:  # Si el usuario existe
        print(f"🟢 Servidor: Enviando respuesta para usuario {user_id}")  # Imprime un mensaje indicando que se enviará una respuesta
        return jsonify({"status": "success", "data": user})  # Retorna una respuesta JSON con el estado 'success' y los datos del usuario
    else:  # Si el usuario no existe
        print(f"🔴 Servidor: Usuario {user_id} no encontrado")  # Imprime un mensaje indicando que el usuario no fue encontrado
        return jsonify({"status": "error", "message": "User not found"}), 404  # Retorna una respuesta JSON con el estado 'error' y un mensaje de error, además del código de estado 404

@app.route('/api/users', methods=['POST'])  # Define una ruta para crear un nuevo usuario usando el método POST
def create_user():  # Define la función 'create_user' que maneja la ruta
    """Endpoint síncrono para crear un usuario"""  # Documentación de la función
    print("🔵 Servidor: Recibida petición para crear usuario")  # Imprime un mensaje indicando que se recibió una petición para crear un usuario

    data = request.get_json()  # Obtiene los datos enviados en formato JSON
    # Verifica que los campos requeridos estén presentes
    if not data or 'name' not in data or 'email' not in data:  # Si los datos no están presentes o faltan los campos 'name' o 'email'
        return jsonify({"status": "error", "message": "Missing required fields"}), 400  # Retorna una respuesta JSON con el estado 'error' y un mensaje de error, además del código de estado 400

    # Simula procesamiento lento (1 segundo)
    time.sleep(1)  # Detiene la ejecución del programa por 1 segundo

    # Genera un nuevo ID para el usuario
    new_id = max(users_db.keys()) + 1  # Obtiene el ID más alto en el diccionario 'users_db' y le suma 1
    new_user = {  # Crea un nuevo diccionario para el usuario
        "id": new_id,  # Asigna el nuevo ID al usuario
        "name": data['name'],  # Asigna el nombre del usuario
        "email": data['email']  # Asigna el correo electrónico del usuario
    }
    users_db[new_id] = new_user  # Agrega el nuevo usuario al diccionario 'users_db'

    print(f"🟢 Servidor: Usuario {new_id} creado exitosamente")  # Imprime un mensaje indicando que el usuario fue creado exitosamente
    return jsonify({"status": "success", "data": new_user}), 201  # Retorna una respuesta JSON con el estado 'success' y los datos del nuevo usuario, además del código de estado 201

if __name__ == '__main__':  # Verifica si el script se está ejecutando directamente
    # Inicia el servidor Flask en modo debug y en el puerto 5000
    print("🚀 Iniciando servidor síncrono en http://localhost:5000")  # Imprime un mensaje indicando que el servidor se está iniciando
    app.run(debug=True, host='0.0.0.0', port=5000)  # Inicia el servidor Flask en modo debug, escuchando en todas las interfaces (0.0.0.0) y en el puerto 5000

# --- Ejemplo de patrón Singleton en Python ---
# class Vehiculo (object):
#     __instancia = None

#     def __new__(cls):
#         if Vehiculo.__instancia is None:
#             print("creacion del objeto")
#             Vehiculo.__instancia = object.__new__(cls)

# if __name__ == '__main__':
#     v1 =  Vehiculo()
#     v2 = Vehiculo()

#     print( v1 is v2)  # Verifica si ambas variables apuntan al mismo objeto
#     print( id(v1), id(v2))  # Muestra los identificadores únicos de los objetos