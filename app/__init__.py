from flask import Flask
from flask_migrate import Migrate
from app.core.routes import core
from app.extensions import db

from app.clientes.routes import bp_clientes
from app.productos.routes import bp_productos
from app.pedidos.routes import bp_pedidos

migrate = Migrate()

def create_app():

    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///techbol.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'clave123'

    db.init_app(app)

    migrate.init_app(app, db)

    # IMPORTAR MODELOS
    from app.clientes.models import Cliente
    from app.productos.models import Producto
    from app.pedidos.models import Pedido
    from app.core.routes import core
    # REGISTRAR BLUEPRINTS
    app.register_blueprint(
        bp_clientes,
        url_prefix='/clientes'
    )

    app.register_blueprint(
        bp_productos,
        url_prefix='/productos'
    )

    app.register_blueprint(
        bp_pedidos,
        url_prefix='/pedidos'
    )
    app.register_blueprint(core)

    return app