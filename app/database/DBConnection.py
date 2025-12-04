import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# carregando variáveis do .env
load_dotenv()

class DBConnection:
    def __init__(self):
        self.config = {
            'host': os.getenv('DB_HOST'),
            'user': os.getenv('DB_USER'),
            'password': os.getenv('DB_PASSWORD'),
            'database': os.getenv('DB_DATABASE')
        }

    def get_connection(self):
        """Abre uma nova conexão e retorna (conn, cursor)."""
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)
            return conn, cursor
        except Error as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            return None, None
