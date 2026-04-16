from flask import render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash, generate_password_hash
from models.usuario_model import UsuarioModel
from functools import wraps

# 8. Controle de Acesso (Decorator)
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

class AuthController:
    @staticmethod
    def login():
        if request.method == 'POST':
            email = request.form.get('email')
            senha = request.form.get('senha')
            model = UsuarioModel()
            user = model.buscar_por_email(email)

            if user:
                if not user['ativo']:
                    flash("⚠️ Usuário bloqueado", "danger")
                    return render_template('login.html')

                if check_password_hash(user['senha'], senha):
                    # Regra de Negócio: Primeiro Acesso
                    if user['ultimo_login'] is None:
                        session['temp_email'] = user['email']
                        return redirect(url_for('primeiro_acesso'))

                    session['user_id'] = user['id']
                    session['email'] = user['email']
                    flash("✅ Login realizado com sucesso", "success")
                    model.registrar_login(email)
                    return redirect(url_for('dashboard'))
                else:
                    # Regra de Negócio: Bloqueio por Tentativas
                    model.atualizar_tentativas(email)
                    if user['tentativas_login'] + 1 >= 3:
                        model.desativar_usuario(email)
                        flash("⚠️ Usuário bloqueado por excesso de tentativas", "danger")
                    else:
                        flash("❌ Usuário ou senha inválidos", "danger")
            else:
                flash("❌ Usuário ou senha inválidos", "danger")
        
        return render_template('login.html')

    @staticmethod
    def logout():
        session.clear()
        flash("👋 Logout realizado com sucesso", "info")
        return redirect(url_for('login'))

    @staticmethod
    def trocar_senha():
        if request.method == 'POST':
            nova_senha = request.form.get('senha')
            email = session.get('temp_email')
            model = UsuarioModel()
            hash_senha = generate_password_hash(nova_senha)
            model.atualizar_senha(email, hash_senha)
            session.pop('temp_email', None)
            flash("✅ Senha atualizada! Faça login novamente.", "success")
            return redirect(url_for('login'))
        return render_template('primeiro_acesso.html')