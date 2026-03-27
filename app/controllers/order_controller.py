from app.database.db import db
from app.models.orders_model import Order #Importamos el modelo
from app.models.customers_model import Customer
#Aqui en el controlador estan las funciones que interactuan directamente con la base de datos

def register_order(id_customer,print_name,material,color,material_quantity,amount, impresion_time):

    if not material:
        material= "No fue proveído"

    if not color:
        color= "No fue proveído"       
    
    if not material_quantity:
        material_quantity= "Pendiente de calcular"

    if not impresion_time:
        impresion_time= 0 
    
    if not amount:
        amount= 0.0

    order= Order(id_customer=id_customer,print_name =print_name,material=material,color=color, material_quantity=material_quantity, impresion_time=impresion_time,amount=amount)
    print("Soy el  diccionario que se va aguardar en el controller-----------------------------",order.to_dict())
    db.session.add(order)
    db.session.commit()
    return order

def get_all_orders():
    all_order= Order.query.all()
    all2 = [order.to_dict() for order in all_order]
    print("Hola, vengo desde el controller y estoy devolviendo todos: ",all2 )
    return all2

def get_orders_by_client(client_id):
    client = Customer.query.get(client_id)

    if not client:
        return {"message": "Cliente no encontrado"}, 404

    orders = [order.to_dict() for order in client.orders]

    print("Órdenes del cliente:", orders)

    return orders

def update_order(order_id, updated_data):
    #Buscarlo
    order_to_update= Order.query.get(order_id)
    if not order_to_update:
        return None
    
    for key, value in updated_data.items(): #Primero  lo iteramos
        setattr(order_to_update, key, value)#Para cada madre que esta guardafda en order_to_update, cambia lo que hay en key, por el valor de value

    db.session.commit()
    return order_to_update

def change_status(order_id, stat):

    order = Order.query.get(order_id)#por default siempre busca el id. IS quieres filtrar ppr algo mas, es filter by

    if not order :
        return None
    
    setattr(order, "state", stat)
    
    db.session.commit()
    return order

