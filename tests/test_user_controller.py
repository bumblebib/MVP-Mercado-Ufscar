import unittest
from app.controllers.user_controller import UserController
from app.models.user import User


class UserControllerTest(unittest.TestCase):

    def setUp(self):
        self.user_controller = UserController()


    def test_login_sucesso(self):
        print("\n ----- teste de controller login ------")
        user = self.user_controller.autenticar("ana.souza@email.com", "senha123")
        self.assertIsNotNone(user, "O método autenticar() retornou None — verifique o banco ou credenciais de teste.")
        self.assertIsInstance(user, User, f"Esperado User, mas retornou {type(user)}")
        self.assertEqual(user.get_nome(), "Ana Souza")

    def test_login_falha(self):
        print("\n ----- teste de controller login_falha ------")
        user = self.user_controller.autenticar("", "")
        self.assertIsNone(user) #se não for feito o login o correto é retornar none

    def test_listar_usuarios(self):
        print("\n ----- teste de controller login_falha ------")
        users = self.user_controller.listar_usuarios()
        self.assertGreater(len(users), 0, "Nenhum usuário retornado do banco.")
        self.assertIsInstance(users[0], User, "Os elementos retornados devem ser instâncias de User.")

    def test_buscar_usuario(self):
        print("\n ------- teste de buscar usuario ------")
        nome = "Ana"
        users = self.user_controller.buscar_por_nome(nome)
        self.assertIsNotNone(users)
        self.assertIsInstance(users[0], User, "Os elementos retornados devem ser instâncias de User.")
        print(f"Usuario encontrado {users.pop(0).get_nome()}")