from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from flask_login import login_user, login_required, logout_user, current_user


auth = Blueprint('auth', __name__)


@auth.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')

        user = User.query.filter_by(email=email).first()
        if user:
            if check_password_hash(user.senha, senha):
                flash('Efetuado login com sucesso', category='success')
                login_user(user, remember=True)
                return redirect(url_for('views.home'))
            else:
                flash('Senha incorreta, tente novamente!', category='error')
        else:
            flash('Email não cadastrado', category='error')

    return render_template("login.html", user=current_user)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        email = request.form.get('email')
        primeiro_Nome = request.form.get('primeiroNome')
        senha1 = request.form.get('senha1')
        senha2 = request.form.get('senha2')

        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email já cadastrado.', category='error')
        elif len(email) < 4:
            flash('Email precisa ter mais de 3 Caracteres', category='error')
        elif len(primeiro_Nome) < 2:
            flash('Primeiro Nome tem que ter mais de 1 Caracter.', category='error')
        elif senha1 != senha2:
            flash('As senhas não coincidem!', category='error')
        elif len(senha1) < 7:
            flash('A Senha tem que ser maior que 7 Caracter', category='error')
        else:
            new_user = User(email=email, primeiro_Nome=primeiro_Nome, senha=generate_password_hash(
                senha1, method='sha256'))
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user, remember=True)
            flash('A Conta foi Criada com Sucesso!', category='success')
            return redirect(url_for('views.home'))

    return render_template("sign_up.html", user=current_user)

