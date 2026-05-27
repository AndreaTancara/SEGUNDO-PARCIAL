from flask import Blueprint, redirect

core = Blueprint("core", __name__)

@core.route("/")
def home():
    return redirect("/productos/")