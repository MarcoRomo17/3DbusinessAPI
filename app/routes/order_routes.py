from flask import jsonify, request, Blueprint
from app.controllers.order_controller import register_order, get_all_orders, update_order, change_status, get_orders_by_client

order_bp = Blueprint("order_bp", __name__, url_prefix="/order")

@order_bp.route("/register", methods=["POST"])
def register():
    """ id_customer,print_name,material,color,material_quantity,amount """
    data= request.json
    print("SOY DATAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",data)
    id_customer = data.get("id_customer")
    print_name = data.get("print_name")
    material = data.get("material")
    color = data.get("color")
    material_quantity = data.get("material_quantity")
    impresion_time = data.get("impresion_time")
    amount = data.get("amount")


    if not id_customer or not print_name:
        return jsonify({"error":"El id del cliente y El nombre de la pieza del encargo del cliente son obligatorios"}), 400
    

    order_registered= register_order(id_customer,print_name,material,color, material_quantity,amount,impresion_time)

    return jsonify({"msg":"Orden creada con exito", "Order": order_registered.to_dict()}),200



@order_bp.route("/getAll", methods=["GET"])
def get_orders():
    all_orders = get_all_orders()

    if not all_orders:
        return jsonify({"msg":"No se encontro nada"}), 200
    
    return jsonify({"msg":"Encontrados con exito", "Ordenes":all_orders}), 200

@order_bp.route("/getByCustomer/<int:customer_id>", methods=["GET"])
def get_orders_by_customer(customer_id):
    
    customer_orders = get_orders_by_client(customer_id)

    if not customer_orders:
        return jsonify({"msg":"No se encontro nada"}), 200
    
    return jsonify({"msg":"Encontrados con exito", "Ordenes":customer_orders}), 200

@order_bp.route("/updateOrder/<int:order_id>", methods=['PUT'])
def update(order_id):
    data=request.json

    print("SOY DATA PARA ACTUALIZAR A UNA ORDEN ", data)
    order_updated= update_order(order_id, data)
    if not order_updated:
        return jsonify({"error":"Orden no encontrada"}),400
    return jsonify({"msg":"Orden actualizada con exito"}),200

@order_bp.route("/updateStatus/<int:order_id>", methods=['PUT'])
def updateStatus(order_id):
    data=request.json

    print("SOY DATA PARA ACTUALIZAR A UNA ORDEN ", data)

    status= data.get("status")
    order_updated= change_status(order_id, status)
    if not order_updated:
        return jsonify({"error":"Orden no encontrada"}),400
    return jsonify({"msg":"Orden actualizada con exito"}),200
