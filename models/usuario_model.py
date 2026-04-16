import mysql.connector
from config import Config

class UsuarioModel:
    def __init__(self):
        self.db = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )
        self.cursor = self.db.cursor(dictionary=True)

    def buscar_por_email(self, email):
        sql = "SELECT * FROM usuarios WHERE email = %s"
        self.cursor.execute(sql, (email,))
        return self.cursor.fetchone()

    def atualizar_tentativas(self, email, reset=False):
        if reset:
            sql = "UPDATE usuarios SET tentativas_login = 0 WHERE email = %s"
        else:
            sql = "UPDATE usuarios SET tentativas_login = tentativas_login + 1 WHERE email = %s"
        self.cursor.execute(sql, (email,))
        self.db.commit()

    def desativar_usuario(self, email):
        sql = "UPDATE usuarios SET ativo = FALSE WHERE email = %s"
        self.cursor.execute(sql, (email,))
        self.db.commit()

    def registrar_login(self, email):
        from datetime import datetime
        sql = "UPDATE usuarios SET ultimo_login = %s, tentativas_login = 0 WHERE email = %s"
        self.cursor.execute(sql, (datetime.now(), email))
        self.db.commit()
        
    def atualizar_senha(self, email, nova_senha_hash):
        from datetime import datetime
        sql = "UPDATE usuarios SET senha = %s, ultimo_login = %s WHERE email = %s"
        self.cursor.execute(sql, (nova_senha_hash, datetime.now(), email))
        self.db.commit()