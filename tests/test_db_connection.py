import unittest
from app.database.DBConnection import DBConnection

class TestDBConnection(unittest.TestCase):

    def setUp(self):
        #executando antes de cada teste
        self.db = DBConnection()

    def test_conectar(self):
        #verifica se a conexão foi estabelecida corretamente
        print("\n----- teste de conectar ao banco de dados -----")
        conn, cursor = self.db.get_connection()
        self.assertIsNotNone(conn, "A conexão não deve ser None")
        self.assertTrue(conn.is_connected(), "A conexão com o banco deve estar ativa")
        cursor.close()
        conn.close()

    def test_executar_query(self):
        #executando uma query simples para validar a comunicação com o banco
        print("\n----- teste de query simples -----")
        conn, cursor = self.db.get_connection()
        try:
            cursor.execute("SELECT DATABASE();")
            result = cursor.fetchall()
            self.assertIsInstance(result, list, "O banco deve retornar o nome do banco ativo")
            self.assertGreater(len(result), 0, "O resultado não deve estar vazio")
            print(f"Banco conectado a: {result}")
        except Exception as e:
            self.fail(f"Erro ao executar query, erro>: {e}")
        finally:
            cursor.close()
            conn.close()