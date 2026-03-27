from app.database.db import db
from app.models.customers_model import Customer #Importamos el modelo

#Aqui en el controlador estan las funciones que interactuan directamente con la base de datos

def register_customer(name,last_name,email,phone):


    if not last_name:
        last_name= "No fue proveido"

    if not email:
        email= "No fue proveido"       
        
    
    customer= Customer(name=name,last_name =last_name,email=email,phone=phone)
    print("Soy el  diccionario que se va aguardar en el controller-----------------------------",customer.to_dict())
    db.session.add(customer)
    db.session.commit()
    return customer

def get_all_customers():
    all_customer= Customer.query.filter_by(isDeleted=False).all()
    all2 = [customer.to_dict() for customer in all_customer]
    print("Hola, vengo desde el controller y estoy devolviendo todos: ",all2 )
    return all2

def get_deleted_customers():
    all_customer= Customer.query.filter_by(isDeleted=True).all()
    all2 = [customer.to_dict() for customer in all_customer]
    print("Hola, vengo desde el controller y estoy devolviendo todos: ",all2 )
    return all2

def update_customer(customer_id, updated_data):
    #Buscarlo
    customer_to_update= Customer.query.get(customer_id)
    if not customer_to_update:
        return None
    
    for key, value in updated_data.items(): #Primero  lo iteramos
        setattr(customer_to_update, key, value)#Para cada madre que esta guardafda en customer_to_update, cambia lo que hay en key, por el valor de value

    db.session.commit()
    return customer_to_update


def delete_customer(customer_id):
    customer = Customer.query.get(customer_id)#por default siempre busca el id. IS quieres filtrar ppr algo mas, es filter by

    if not customer :
        return None
    
    setattr(customer, "isDeleted", True)
    
    #db.session.delete(customer)
    db.session.commit()
    return customer