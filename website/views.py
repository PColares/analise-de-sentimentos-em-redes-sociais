from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from . import db
from .models import User, Note
from . import twitterfy

views = Blueprint('views', __name__)

# Rota da Tela Principal
@views.route('/home', methods=["POST", "GET"])
@login_required
def home():
	return render_template("home.html", user=current_user)


# Rota da tela de cadastrar palavra chaves
@views.route('/cadastrarpalavras', methods=["POST", "GET"])
@login_required
def cadastropalavrachave():

	if request.method == "POST": 
		palavrachave = request.form.get("palavrachave")
		#note = Note.query.filter_by(palavrachave=palavrachave).first()
		#periodoinicial = request.form["periodoinicial"]
		#periodofinal = request.form["periodofinal"]
		

		#new_note = Note(palavrachave= palavrachave)
		#db.session(new_note)
		#db.commit()
		return render_template("dashboard.html", user=current_user, graph1=twitterfy.search_twitter(palavrachave))
		#return redirect("http://localhost:5000/dashboard/"+palavrachave,code=200)
		#return render_template("resultado.html",palavrachave=palavrachave)
	else:
		return render_template("cadastrarpalavra.html", user=current_user)


# Rota da tela de Dados Pessoais
@views.route('/dados_pessoais')
@login_required
def dadospessoais():
	return render_template("dados_pessoais.html", user=current_user)

# Rota da tela de Pesquisa
@views.route('/pesquisa')
@login_required
def pesquisa():
	#new_note = Note(data=note, user_id=current_user)
	#db.session.add(new_note)
	#db.session.commit()
	return render_template("pesquisa.html", user=current_user)

@views.route("/twitter/<keyword>")
def twitter(keyword):
	return twitterfy.search_twitter(keyword)

# Rota da tela de dashboard
@views.route('/dashboard/')
@login_required
def dashboard_nowords():
	return render_template("dashboard.html", user=current_user, graph1=twitterfy.search_twitter(""))

@views.route('/dashboard/<keyword>')
@login_required
def dashboard(keyword):
	return render_template("dashboard.html", user=current_user, graph1=twitterfy.search_twitter(keyword))