import unittest
from app.app import app
from app.models.user import User
from app.controllers.report_controller import ReportController
import os


class TestReportController(unittest.TestCase):
    def setUp(self):
        # configuraçoes de app
        self.app = app
        self.app_context = self.app.app_context()
        self.app_context.push()

        # cria um usuário administrador
        self.admin_user = User(1, nome="Admin", email="admin@email.com", perfil="administrador")
        # cria um usuário funcionario
        self.fun_user = User(2, nome="Func", email="func@email.com", perfil="usuario")

        self.adminReport = ReportController(self.admin_user)
        self.funReport = ReportController(self.fun_user)

    def tearDown(self):
        self.app_context.pop()

    def test_listar_movimentacoes(self):
        print("\n----- listar movimentacoes como admin -----")
        mov = self.adminReport.listar_movimentacoes()
        self.assertTrue(len(mov) > 0)
        print(mov.pop(0))

    def test_listar_movimentacoes_validade(self):
        print("\n ------ listar movimentacoes com validde como admin -----")
        mov = self.adminReport.movimentacoes_por_validade()
        self.assertTrue(len(mov) > 0)
        print(mov.pop(0))

    def test_buscar_relatorio(self):
        print("\n----- buscar_relatorio como admin -----")
        dado = "Ana"
        mov = self.adminReport.buscar_relatorio(dado)
        self.assertTrue(len(mov) > 0)
        print(mov.pop(0))

    def test_gerar_relatorio_csv_de_movimentacao(self):
        print("\n----- gerar relatorio como admin -----")

        # Gera o CSV no disco
        file_path = self.adminReport.gerar_relatorio_csv(0)

        if file_path is None:
            self.skipTest("Sem dados no banco para gerar relatório")

        # Verifica se o arquivo foi criado e contém conteúdo
        self.assertIsNotNone(file_path, "O relatório não deve ser None")
        self.assertTrue(os.path.exists(file_path))

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("nomeProd", content)
        self.assertIn("saldoProd", content)
        print(f"Relatório gerado e salvo em: {file_path}")


    def test_gerar_relatorio_csv_de_vencimento_de_produtos(self):
        print("\n----- gerar relatorio como admin -----")

        # Gera o CSV no disco
        file_path = self.adminReport.gerar_relatorio_csv(0)

        if file_path is None:
            self.skipTest("Sem dados no banco para gerar relatório")

        # Verifica se o arquivo foi criado e contém conteúdo
        self.assertIsNotNone(file_path, "O relatório não deve ser None")
        self.assertTrue(os.path.exists(file_path))

        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn("nomeProd", content)
        self.assertIn("saldoProd", content)
        print(f"Relatório gerado e salvo em: {file_path}")



