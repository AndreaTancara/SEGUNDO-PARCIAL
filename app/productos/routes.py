from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for
)

from app.extensions import db

from app.productos.models import Producto

bp_productos = Blueprint(
    "bp_productos",
    __name__,
    template_folder="templates"
)

# ==================================
# LISTAR
# ==================================

@bp_productos.route("/")
def index():

    productos = Producto.query.all()

    return render_template(
        "productos/index.html",
        productos=productos
    )

# ==================================
# CREAR
# ==================================

@bp_productos.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "GET":

        return render_template(
            "productos/create.html"
        )

    elif request.method == "POST":

        nombre = request.form.get("nombre")

        precio = request.form.get("precio")

        stock = request.form.get("stock")

        producto = Producto(
            nombre=nombre,
            precio=precio,
            stock=stock
        )

        db.session.add(producto)

        db.session.commit()

        return redirect(
            url_for("bp_productos.index")
        )
    
# ==================================
# EDITAR
# ==================================

@bp_productos.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    producto = Producto.query.get_or_404(id)

    if request.method == "GET":

        return render_template(
            "productos/edit.html",
            producto=producto
        )

    elif request.method == "POST":

        producto.nombre = request.form.get("nombre")

        producto.precio = request.form.get("precio")

        producto.stock = request.form.get("stock")

        db.session.commit()

        return redirect(
            url_for("bp_productos.index")
        )

# ==================================
# ELIMINAR
# ==================================

@bp_productos.route("/delete/<int:id>")
def delete(id):

    producto = Producto.query.get_or_404(id)

    db.session.delete(producto)

    db.session.commit()

    return redirect(
        url_for("bp_productos.index")
    )