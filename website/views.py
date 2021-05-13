from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from . import db
from .models import User

views = Blueprint('views', __name__)

@views.route('/home', methods=["POST", "GET"])
@login_required
def home():
	return render_template("home.html", user=current_user)

@views.route('/cadastrarpalavras', methods=["POST", "GET"])
@login_required
def cadastropalavrachave():

	if request.method == "POST": 
		palavrachave = request.form.get("palavrachave")
		#note = Note.query.filter_by(palavrachave=palavrachave).first()
		periodoinicial = request.form["periodoinicial"]
		periodofinal = request.form["periodofinal"]
		

		#new_note = Note(palavrachave= palavrachave)
		#db.session(new_note)
		#db.commit()

		return render_template("resultado.html",palavrachave=palavrachave)
	else:
		return render_template("cadastrarpalavra.html", user=current_user)

@views.route('/pesquisa')
@login_required
def pesquisa():
	return render_template("pesquisa.html", user=current_user)

@views.route('/dashboard')
@login_required
def dashboard():
	return render_template("dashboard.html", user=current_user)