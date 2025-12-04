import unittest
from app.repositories.product_repository import ProductRepo

class TestProductRepo(unittest.TestCase):

    def setUp(self):
        #cria a isntancia do repositório
        self.repo = ProductRepo()

    def test_listar_produtos(self):
        #testa se listar produtos retorna uma lista
        print("\n----- teste de listar produtos -----")
        result = self.repo.listar_produtos()
        self.assertIsInstance(result, list)
        print(f"Exemplo de produto: {result[0].get_nome()}")
        print("Query Realizada com sucesso")

    def test_listar_data_validade(self):
        #testa se listar data de validade retorna uma lista
        print("\n----- teste de listar produtos pela validade -----")
        result = self.repo.listar_data_validade()
        self.assertIsInstance(result, list)
        print(f"Exemplo de produto: {result[0].get_nome()}")
        print("Query Realizada com sucesso")
