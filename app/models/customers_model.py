from app.database.db import db

class Customer(db.Model):
    __tablename__="customers"
    id_customer = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50),nullable=False )
    last_name = db.Column(db.String(50))
    email = db.Column(db.String(50))
    phone = db.Column(db.String(12), nullable=False, unique=True)
    isDeleted= db.Column(db.Boolean, default=False)

    orders= db.relationship("Order", backref="client", lazy=True)

    #funcion para convertir a diccionario
    def to_dict(self):
        customer={
            'id':self.id_customer,
            'name':self.name,
            'last_name':self.last_name,
            'email':self.email,
            'phone':self.phone,
            'isDeleted':self.isDeleted

        }

        return customer
    