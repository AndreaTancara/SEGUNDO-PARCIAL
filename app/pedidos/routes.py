from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for
)

from app.extensions import db

from app.pedidos.models import Pedido
from app.clientes.models import Cliente
from app.productos.models import Producto

bp_pedidos = Blueprint(
    'bp_pedidos',
    __name__,
    template_folder='templates'
)

# =========================
# LISTAR
# =========================

@bp_pedidos.route("/")
def index():

    pedidos = Pedido.query.all()

    return render_template(
        'pedidos/index.html',
        pedidos=pedidos
    )

# =========================
# CREAR
# =========================

@bp_pedidos.route(
    "/create",
    methods=['GET', 'POST']
)
def create():

    clientes = Cliente.query.all()
    productos = Producto.query.all()

    if request.method == 'POST':

        pedido = Pedido(

            monto=request.form.get('monto'),

            cliente_id=request.form.get(
                'cliente_id'
            ),

            producto_id=request.form.get(
                'producto_id'
            )

        )

        db.session.add(pedido)
        db.session.commit()

        return redirect(
            url_for('bp_pedidos.index')
        )

    return render_template(
        'pedidos/create.html',
        clientes=clientes,
        productos=productos
    )

# =========================
# EDITAR
# =========================

@bp_pedidos.route(
    "/edit/<int:id>",
    methods=['GET', 'POST']
)
def edit(id):

    pedido = Pedido.query.get_or_404(id)

    clientes = Cliente.query.all()

    productos = Producto.query.all()

    if request.method == 'POST':

        pedido.monto = request.form.get(
            'monto'
        )

        pedido.cliente_id = request.form.get(
            'cliente_id'
        )

        pedido.producto_id = request.form.get(
            'producto_id'
        )

        db.session.commit()

        return redirect(
            url_for('bp_pedidos.index')
        )

    return render_template(
        'pedidos/edit.html',
        pedido=pedido,
        clientes=clientes,
        productos=productos
    )
# =========================
# ELIMINAR
# =========================

@bp_pedidos.route("/delete/<int:id>")
def delete(id):

    pedido = Pedido.query.get_or_404(id)

    db.session.delete(pedido)
    db.session.commit()

    return redirect(
        url_for('bp_pedidos.index')
    )