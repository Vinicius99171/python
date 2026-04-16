"""
Script auxiliar para criar um usuário no banco MySQL.
Uso:
  python scripts/create_user.py

O script pede email e senha, gera o hash e insere na tabela `usuarios`.
Certifique-se de que o MySQL esteja rodando e as credenciais em `config.py` estejam corretas.
"""
from getpass import getpass
import mysql.connector
from werkzeug.security import generate_password_hash
from config import Config

def main():
    email = input('Email: ').strip()
    senha = getpass('Senha: ')
    senha_conf = getpass('Confirme a senha: ')
    if senha != senha_conf:
        print('Senhas não conferem.')
        return

    hash_senha = generate_password_hash(senha)

    db = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB
    )
    cursor = db.cursor()
    sql = "INSERT INTO usuarios (email, senha) VALUES (%s, %s)"
    try:
        cursor.execute(sql, (email, hash_senha))
        db.commit()
        print('Usuário criado com sucesso.')
    except mysql.connector.Error as e:
        print('Erro ao criar usuário:', e)
    finally:
        cursor.close()
        db.close()

if __name__ == '__main__':
    main()
