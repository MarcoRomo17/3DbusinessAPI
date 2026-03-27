from flask import Flask #todas son importaciones de las librerias. Te las paso asi todas, pero de momento no se cuales usaremos
from .config import Config
from .database.db import db #En este es una importacion de un archivo de una carpeta (que en un rato haremos)
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager

#instancias de esa libreria
migrate= Migrate()
jwt = JWTManager()

def create_app():
    app= Flask(__name__)
    app.config.from_object(Config)

    from app.models.customers_model import Customer
    from app.models.orders_model import Order

   

    db.init_app(app)
    migrate.init_app(app, db)

    #Las rutas
    #Tenemos que traernos las rutas. En otras palabras, los enpoints, ya que estos los guardamos en otros archivos. Se meneja muy distinto a JS, si quieres que te esplique eso, dime en persona. Los archivos a los que hace rreferencia los crearemos despues
    #Importamos las rutas y las "registramos" para poderlas usar. Si no se registran, no se pueden usar

    from app.routes.customer_routes import customer_bp
    app.register_blueprint(customer_bp)

    from app.routes.order_routes import order_bp
    app.register_blueprint(order_bp)

    CORS(app)
    return app