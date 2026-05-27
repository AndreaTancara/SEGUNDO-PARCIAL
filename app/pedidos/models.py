from app.extensions import db
from datetime import datetime

class Pedido(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    fecha = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    monto = db.Column(
        db.Float,
        nullable=False
    )

    producto_id = db.Column(
        db.Integer,
        db.ForeignKey('producto.id')
    )

    cliente_id = db.Column(
        db.Integer,
        db.ForeignKey('cliente.id')
    )

    producto = db.relationship(
        'Producto',
        backref='pedidos'
    )

    cliente = db.relationship(
        'Cliente',
        backref='pedidos'
    )