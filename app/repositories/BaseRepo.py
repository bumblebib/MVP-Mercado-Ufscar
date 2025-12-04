from app.database.DBConnection import DBConnection
from mysql.connector import Error

class BaseRepo:
    def __init__(self):
        self.db = DBConnection()

    def escrever(self, query, dados):
        conn, cursor = self.db.get_connection()
        if not conn or not cursor:
            print("Erro: não foi possível abrir conexão com o banco.")
            return False
        try:
            cursor.callproc(query, dados)
            conn.commit()
            return True
        except Error as e:
            print(f"Erro ao executar query {query} erro: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def buscar(self, query, dados=None):
        conn, cursor = self.db.get_connection()
        if not conn or not cursor:
            print("Erro: não foi possível abrir conexão com o banco.")
            return False
        try:
            cursor.execute(query, dados if dados else [])
            resultados = cursor.fetchall()
            return resultados if resultados else False
        except Error as e:
            print(f"Erro ao executar query {query} erro: {e}")
            return False
        finally:
            cursor.close()
            conn.close()
