import os
from flask import send_file, current_app
from .stockController import StockController
from .user_controller import UserController
from app.repositories.transaction_repository import TransactionRepo
from datetime import datetime
import csv


class ReportController:

    def __init__(self, current_user):
        self.current_user = current_user
        self.stockControl = StockController(current_user)
        self.userControl = UserController()
        self.transactionRepo = TransactionRepo()

    def listar_usuarios(self):
        return self.userControl.listar_usuarios()

    def listar_movimentacoes(self):
        relatorio_movimentacao = []

        produtos = self.stockControl.listar_produtos()
        if produtos and not isinstance(produtos[0], dict):
            produtos = [p.__dict__ for p in produtos]

        movimentacoes = self.transactionRepo.listar_movimentacoes()
        usuarios = self.userControl.listar_usuarios()

        produtos_dict = {p['id']: p for p in produtos}
        user_dict = {int(u.get_id()): u for u in usuarios}

        if movimentacoes is None:
            return relatorio_movimentacao

        for m in movimentacoes:
            produto_id = m.get_id_produto()
            usuario_id = m.get_id_usuario()
            produto = produtos_dict.get(produto_id)
            usuario = user_dict.get(usuario_id)

            if not produto or not usuario:
                continue

            if self.current_user.perfil != "administrador":
                relatorio_movimentacao.append({
                    "nomeProd": produto['nome'],
                    "saldoProd": produto['saldo'],
                    "tipoMovimentacao": m.get_tipo(),
                    "qtdMovimentacao": m.get_quantidade(),
                    "dataMovimentacao": m.get_data(),
                    "validadeProd": produto['validade'],
                    "Observação": m.get_observacao()
                })
            else:
                relatorio_movimentacao.append({
                    "nomeProd": produto['nome'],
                    "saldoProd": produto['saldo'],
                    "catProd": produto['categoria'],
                    "statusProd": produto['status'],
                    "tipoMovimentacao": m.get_tipo(),
                    "usuario": usuario.get_nome(),
                    "emailUsuario": usuario.get_email(),
                    "qtdMovimentacao": m.get_quantidade(),
                    "dataMovimentacao": m.get_data(),
                    "validadeProd": produto['validade'],
                    "Observação": m.get_observacao()
                })

        return relatorio_movimentacao

    def movimentacoes_por_validade(self):
        relatorio_movimentacao = []

        produtos = self.stockControl.listar_validade_dos_produtos()

        movimentacoes = self.transactionRepo.listar_movimentacoes()
        usuarios = self.userControl.listar_usuarios()

        produtos_dict = {p['id']: p for p in produtos}
        user_dict = {int(u.get_id()): u for u in usuarios}

        for m in movimentacoes:
            produto_id = m.get_id_produto()
            usuario_id = m.get_id_usuario()
            produto = produtos_dict.get(produto_id)
            usuario = user_dict.get(usuario_id)


            if not produto or not usuario:
                continue

            if produto['status_validade'] != "Dentro da Validade":
                if self.current_user.perfil != "administrador":
                    relatorio_movimentacao.append({
                        "nomeProd": produto['nome'],
                        "saldoProd": produto['saldo'],
                        "tipoMovimentacao": m.get_tipo(),
                        "qtdMovimentacao": m.get_quantidade(),
                        "dataMovimentacao": m.get_data(),
                        "validadeProd": produto['validade'],
                        "status_validade": produto['status_validade'],
                        "Observação": m.get_observacao()
                    })
                else:
                    relatorio_movimentacao.append({
                        "nomeProd": produto['nome'],
                        "saldoProd": produto['saldo'],
                        "catProd": produto['categoria'],
                        "statusProd": produto['status'],
                        "tipoMovimentacao": m.get_tipo(),
                        "usuario": usuario.get_nome(),
                        "emailUsuario": usuario.get_email(),
                        "qtdMovimentacao": m.get_quantidade(),
                        "dataMovimentacao": m.get_data(),
                        "validadeProd": produto['validade'],
                        "status_validade": produto['status_validade'],
                        "Observação": m.get_observacao()
                    })

        return relatorio_movimentacao

    def buscar_relatorio(self, dado):
        movimentos = self.listar_movimentacoes()
        dados = []

        # normaliza o texto para não ser case sensitive
        dado = dado.lower()

        for mov in movimentos:
            # percorre somente os valores, não as chaves
            for valor in mov.values():
                if valor is not None and dado in str(valor).lower():
                    dados.append(mov)
                    break  # já achou nesse movimento, pode parar
        return dados

    def gerar_relatorio_csv(self, opcao):
        month = datetime.today().month
        year = datetime.today().year

        if opcao == 0:
            dados = self.listar_movimentacoes()
            file_name = f'movimentacoes-{month}-{year}.csv'
        else:
            dados = self.movimentacoes_por_validade()
            file_name = f'movimentacao-fora-validade-{month}-{year}.csv'

        if not dados or len(dados) == 0:
            print("Nenhum dado disponível para gerar o relatório CSV")
            return None

        # Diretório absoluto dentro da aplicação
        base_path = os.path.join(current_app.root_path, 'report_docs')
        os.makedirs(base_path, exist_ok=True)

        file_path = os.path.join(base_path, file_name)

        print("CSV SALVO EM:", file_path)

        # Salvando o arquivo CSV
        with open(file_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=dados[0].keys())
            writer.writeheader()
            writer.writerows(dados)

        return file_path

    def gerar_relatorio(self, opcao):
        file_path = self.gerar_relatorio_csv(opcao)
        return send_file(file_path, as_attachment=True, download_name=os.path.basename(file_path))





