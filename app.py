from flask import Flask, render_template
from config import Config
from controllers.auth_controller import AuthController, login_required

app = Flask(__name__, template_folder='views/templates', static_folder='views/static')
app.config.from_object(Config)

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    return AuthController.login()

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/primeiro-acesso', methods=['GET', 'POST'])
def primeiro_acesso():
    return AuthController.trocar_senha()

@app.route('/logout')
def logout():
    return AuthController.logout()

if __name__ == '__main__':
    app.run(debug=True)