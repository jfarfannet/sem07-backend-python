from flask import Flask, request, jsonify, send_file
from config import Config
from models import db, Producto
from sqlalchemy.exc import IntegrityError
import json

# Crear la aplicación Flask
app = Flask(__name__)
app.config.from_object(Config)

# Inicializar la BD
db.init_app(app)

@app.before_request
def create_tables():
    """Crear las tablas si no existen"""
    db.create_all()

@app.route('/api/productos/', methods=['GET'])
def obtener_productos():
    """Obtener lista de todos los productos"""
    try:
        productos = Producto.query.all()
        return jsonify([p.to_dict() for p in productos]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/productos/', methods=['POST'])
def crear_producto():
    """Crear un nuevo producto"""
    data = request.get_json()
    
    # Validaciones
    if not data or not data.get('nombre'):
        return jsonify({'error': 'El nombre es requerido'}), 400
    if not data.get('precio') and data.get('precio') != 0:
        return jsonify({'error': 'El precio es requerido'}), 400
    if data.get('stock') is None:
        return jsonify({'error': 'El stock es requerido'}), 400
    
    # Validar que precio sea positivo
    try:
        precio = float(data['precio'])
        if precio < 0:
            return jsonify({'error': 'El precio no puede ser negativo'}), 400
    except (ValueError, TypeError):
        return jsonify({'error': 'El precio debe ser un número'}), 400
    
    # Validar que stock sea no negativo
    try:
        stock = int(data['stock'])
        if stock < 0:
            return jsonify({'error': 'El stock no puede ser negativo'}), 400
    except (ValueError, TypeError):
        return jsonify({'error': 'El stock debe ser un número entero'}), 400
    
    try:
        nuevo_producto = Producto(
            nombre=data['nombre'].strip(),
            descripcion=data.get('descripcion', ''),
            precio=precio,
            stock=stock
        )
        db.session.add(nuevo_producto)
        db.session.commit()
        return jsonify(nuevo_producto.to_dict()), 201
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': f"El producto con nombre '{data['nombre']}' ya existe"}), 409
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error al crear el producto: {str(e)}'}), 500

@app.route('/api/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    """Obtener un producto por ID"""
    try:
        producto = Producto.query.get(id)
        if not producto:
            return jsonify({'error': f'Producto con ID {id} no encontrado'}), 404
        return jsonify(producto.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/productos/<int:id>', methods=['PUT'])
def actualizar_producto(id):
    """Actualizar un producto existente"""
    try:
        producto = Producto.query.get(id)
        if not producto:
            return jsonify({'error': f'Producto con ID {id} no encontrado'}), 404
        
        data = request.get_json()
        
        if 'nombre' in data and data['nombre']:
            producto.nombre = data['nombre'].strip()
        if 'descripcion' in data:
            producto.descripcion = data['descripcion']
        if 'precio' in data:
            try:
                precio = float(data['precio'])
                if precio < 0:
                    return jsonify({'error': 'El precio no puede ser negativo'}), 400
                producto.precio = precio
            except (ValueError, TypeError):
                return jsonify({'error': 'El precio debe ser un número'}), 400
        if 'stock' in data:
            try:
                stock = int(data['stock'])
                if stock < 0:
                    return jsonify({'error': 'El stock no puede ser negativo'}), 400
                producto.stock = stock
            except (ValueError, TypeError):
                return jsonify({'error': 'El stock debe ser un número entero'}), 400
        
        db.session.commit()
        return jsonify(producto.to_dict()), 200
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': f"El nombre '{data.get('nombre')}' ya está en uso"}), 409
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error al actualizar el producto: {str(e)}'}), 500

@app.route('/api/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    """Eliminar un producto"""
    try:
        producto = Producto.query.get(id)
        if not producto:
            return jsonify({'error': f'Producto con ID {id} no encontrado'}), 404
        
        db.session.delete(producto)
        db.session.commit()
        return jsonify({'mensaje': f'Producto con ID {id} eliminado exitosamente'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error al eliminar el producto: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health():
    """Verificar el estado de la aplicación"""
    return jsonify({'status': 'ok', 'mensaje': 'API funcionando correctamente'}), 200

@app.route('/docs', methods=['GET'])
def swagger_ui():
    """Servir la documentación Swagger"""
    html = """
    <!DOCTYPE html>
    <html>
      <head>
        <title>Documentación API Productos</title>
        <meta charset="utf-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist@3/swagger-ui.css">
      </head>
      <body>
        <div id="swagger-ui"></div>
        <script src="https://unpkg.com/swagger-ui-dist@3/swagger-ui.js"></script>
        <script>
        SwaggerUIBundle({
            url: "/swagger.json",
            dom_id: '#swagger-ui',
            presets: [
                SwaggerUIBundle.presets.apis,
                SwaggerUIBundle.SwaggerUIStandalonePreset
            ],
            layout: "BaseLayout"
        })
        </script>
      </body>
    </html>
    """
    return html, 200, {'Content-Type': 'text/html'}

@app.route('/swagger.json', methods=['GET'])
def swagger_json():
    """Servir el archivo OpenAPI JSON"""
    try:
        with open('swagger.json', 'r', encoding='utf-8') as f:
            swagger_data = json.load(f)
        return jsonify(swagger_data), 200
    except Exception as e:
        return jsonify({'error': f'Error al cargar la documentación: {str(e)}'}), 500

@app.errorhandler(404)
def no_encontrado(error):
    """Manejador para errores 404"""
    return jsonify({'error': 'Recurso no encontrado'}), 404

@app.errorhandler(500)
def error_servidor(error):
    """Manejador para errores 500"""
    return jsonify({'error': 'Error interno del servidor'}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
