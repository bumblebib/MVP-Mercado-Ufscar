import unittest
from app.repositories.transaction_repository import TransactionRepo

class TestTransactionRepo(unittest.TestCase):

    def setUp(self):
        self.repo = TransactionRepo()

    def test_listar_movimentacoes(self):
        print("\n----- listar movimentacoes -----")
        result = self.repo.listar_movimentacoes()
        self.assertTrue(result)

    def test_inserir_entrada(self):
        print("\n----- inserir movimentacao de entrada -----")
        result = self.repo.inserir_movimentacao(1, 10,1, "Reposição de itens")
        self.assertTrue(result)

    def test_inserir_saida(self):
        print("\n----- inserir movimentação de saida -----")
        result = self.repo.inserir_movimentacao(1, -6, 2, "Saída para venda")
        self.assertTrue(result)
