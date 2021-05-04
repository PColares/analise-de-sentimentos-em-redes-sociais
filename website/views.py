from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user

views = Blueprint('views', __name__)

@views.route('/', methods=["POST", "GET"])
@login_required
def home():
	if request.method == "POST": 
		palavrachave = request.form["palavrachave"]
		periodoinicial = request.form["periodoinicial"]
		periodofinal = request.form["periodofinal"]

		return render_template("resultado.html",palavrachave=palavrachave,periodoinicial=periodoinicial,periodofinal=periodofinal)
	else:
		return render_template("home.html", user=current_user)


#@app.route("/result", methods=["POST", "GET"])
def form():
	if request.method == "POST": 
		palavrachave = request.form["palavrachave"]
		periodoinicial = request.form["periodoinicial"]
		periodofinal = request.form["periodofinal"]

		return render_template("teste.html",palavrachave=palavrachave,periodoinicial=periodoinicial,periodofinal=periodofinal)
	else:
		return render_template("data.html")