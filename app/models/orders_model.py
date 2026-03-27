from app.database.db import db
from datetime import datetime


class Order(db.Model):
    __tablename__="orders"
    id_order= db.Column(db.Integer, primary_key=True)
    id_customer= db.Column(db.Integer, db.ForeignKey("customers.id_customer"))
    print_name=db.Column(db.String(50), nullable=False)
    material = db.Column(db.String(50)) #Aqui se especifica el tipo de material que se pide, 
    color=db.Column(db.String(20))
    material_quantity = db.Column(db.String(50))#Se llenara despues de hacer una cotizacion manual, asi como el siguiente campo
    impresion_time = db.Column(db.Integer)#guardara el tiempo en cantidad de minutos
    amount = db.Column(db.Float)# total
    state= db.Column(db.String(20), default="recibido")#LLevara recibido,en proceso,y listo
    registered_at= db.Column(db.DateTime, default=datetime.now() ) #Fecha en que se hizo el pedido
    
    #funcion para convertir a diccionario

    def to_dict(self):#ponemos que ea opcional el order
        order={

            'id_order':self.id_order,
            'id_customer':self.id_customer,
            'print_name':self.print_name,
            'material':self.material,
            'color':self.color,
            'material_quantity':self.material_quantity,
            'impresion_time':self.impresion_time,
            'amount':self.amount,
            'state':self.state,
            'registered_at':self.registered_at
        }

        return order
    