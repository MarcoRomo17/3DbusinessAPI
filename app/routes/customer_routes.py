from flask import jsonify, request, Blueprint
from app.controllers.customer_controller import register_customer, get_all_customers, get_deleted_customers, delete_customer, update_customer

customer_bp = Blueprint("customer_bp", __name__, url_prefix="/customer")

@customer_bp.route("/register", methods=["POST"])
def register():
    data= request.json
    print("SOY DATAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",data)
    name = data.get("name")
    last_name = data.get("last_name")
    email = data.get("email")
    phone = data.get("phone")
    

    if not name or not phone:
        return jsonify({"error":"Nombre y telefono del cliente son obligatorios"}), 400
    

    customer_registered= register_customer(name,last_name,email,phone)

    return jsonify({"msg":"Cliente creado con exito", "Cliente": customer_registered.to_dict()}),200



@customer_bp.route("/getAll", methods=["GET"])
def get_customers():
    all_customers = get_all_customers()

    if not all_customers:
        return jsonify({"msg":"No se encontro nada"}), 200
    
    return jsonify({"msg":"Encontrados con exito", "Clientes":all_customers}), 200

@customer_bp.route("/getAllDeleted", methods=["GET"])
def get_d_customers():
    deleted_customers = get_deleted_customers()

    if not deleted_customers:
        return jsonify({"msg":"No se encontro nada"}), 200
    
    return jsonify({"msg":"Encontrados con exito", "Clientes":deleted_customers}), 200

@customer_bp.route("/update/<int:customer_id>", methods=['PUT'])
def update(customer_id):
    data=request.json

    print("SOY DATA PARA ACTUALIZAR A UN CLIENTE ", data)
    customer_updated= update_customer(customer_id, data)
    if not customer_updated:
        return jsonify({"error":"customer no encontrado"}),400
    return jsonify({"msg":"customer actualizado con exito"}),200

@customer_bp.route("/delete/<int:customer_id>", methods=['DELETE'])
def delete(customer_id):
    customer_deleted= delete_customer(customer_id)
    if not customer_deleted:
        return jsonify({"error":"customer no encontrado"}),400
    return jsonify({"msg":"customer eliminado con exito"}),200