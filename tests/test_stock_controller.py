import unittest
from datetime import date, timedelta

from app.controllers.stockController import StockController
from app.models.user import User

class StockControllerIntegrationTest(unittest.TestCase):

    def setUp(self):
        # cria um usuário administrador
        self.admin_user = User(1, nome="Admin", email="admin@email.com", perfil="administrador")
        # cria um usuário funcionario
        self.fun_user = User(2, nome="Func", email="func@email.com", perfil="usuario")

        #cria os controllers com usuários reais
        self.admin_controller = StockController(self.admin_user)
        self.fun_controller = StockController(self.fun_user)

    def test_listar_produtos_admin(self):
        produtos = self.admin_controller.listar_produtos()

        self.assertGreater(len(produtos), 0)

        p = produtos[0]
        #campos esperados para admin
        expected_keys = {"id", "nome", "categoria", "saldo", "status", "validade", "preco"}
        self.assertTrue(expected_keys.issubset(p.keys()))

    def test_listar_produtos_funcionario(self):
        produtos = self.fun_controller.listar_produtos()

        self.assertGreater(len(produtos), 0)

        p = produtos[0]

        # Campos esperados para funcionário
        expected_keys = {"id", "nome", "saldo", "status", "validade"}
        self.assertTrue(expected_keys.issubset(p.keys()))

        # Campos proibidos
        self.assertNotIn("categoria", p)
        self.assertNotIn("preco", p)

    def test_listar_produtos_para_vencer(self):
        print("\n----- checar se os destaque estão corretos -----")
        produtos = self.admin_controller.listar_validade_dos_produtos()
        hoje = date.today()

        for p in produtos:
            validade = p.get("validade")

            if validade:
                destaque_sistema = p.get("status_validade") == "Próximo"
                destaque_esperado = (validade - hoje) <= timedelta(days=7) and validade >= hoje

                self.assertEqual(destaque_sistema, destaque_esperado)

        print(f"\n Exemplo de produto: {produtos[0]}\n")

    def test_buscar_produto(self):
        print("\n----- buscar produtos por nome -----")
        produtos = self.admin_controller.buscar_produto("Leite")
        self.assertIsNotNone(produtos)
        print(produtos[0].__dict__)

    def test_buscar_produto_inexistente(self):
        print("\n----- buscar produtos por nome inexistentes -----")
        resultado = self.admin_controller.buscar_produto("ProdutoInexistente")
        self.assertFalse(resultado)

    def test_adicionar_movimentacao_entrada(self):
        print("\n----- adicionar movimentacao entrada -----")
        sucesso = self.admin_controller.adicionar_movimentacao("entrada", [1, 5, 1, "Teste Entrada"])
        self.assertTrue(sucesso)

    def test_adicionar_movimentacao_saida(self):
        print("\n----- adicionar movimentacao saida -----")
        sucesso = self.admin_controller.adicionar_movimentacao("saida", [1,2,1, "Teste Saida"])
        self.assertTrue(sucesso)