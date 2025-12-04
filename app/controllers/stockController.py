from app.repositories.product_repository import ProductRepo
from app.repositories.transaction_repository import TransactionRepo
from datetime import date, timedelta

class StockController:
    def __init__(self, current_user):
        self.current_user = current_user
        self.prodRepo = ProductRepo()
        self.transRepo = TransactionRepo()

    def listar_produtos(self):
        produtos = self.prodRepo.listar_produtos()

        # Padroniza para dict
        produtos = [{
            "id": p.get_id_produto(),
            "nome": p.get_nome(),
            "categoria": p.get_categoria(),
            "saldo": p.get_saldo(),
            "status": p.get_status(),
            "validade": p.get_validade(),
            "preco": p.get_preco()
        } for p in produtos]

        # Funcionário vê apenas campos reduzidos
        if self.current_user.perfil != "administrador":
            for p in produtos:
                p.pop("categoria", None)
                p.pop("preco", None)
            return produtos

        # Admin vê tudo
        return produtos

    def listar_validade_dos_produtos(self):
        produtos = self.prodRepo.listar_data_validade()
        hoje = date.today()
        alerta_dias = timedelta(days=7)

        produtos_destacados = []
        for p in produtos:
            validade = p.get_validade()
            status_validade = "Dentro da Validade"

            if validade:
                if validade < hoje:
                    status_validade = "Vencido"
                elif validade - hoje <= alerta_dias:
                    status_validade = "Próximo"

            base = {
                "id": p.get_id_produto(),
                "nome": p.get_nome(),
                "saldo": p.get_saldo(),
                "validade": validade,
                "status_validade": status_validade
            }

            if self.current_user.perfil == "administrador":
                base.update({
                    "categoria": p.get_categoria(),
                    "status": p.get_status(),
                    "preco": p.get_preco(),
                })

            produtos_destacados.append(base)
        return produtos_destacados

    def buscar_produto(self, nome_produto):
        produtos = self.prodRepo.buscar_produto(nome_produto)
        if not produtos:
            return None
        return produtos

    def adicionar_movimentacao(self, tipo, dados_movimentacao):
        idProd = dados_movimentacao[0]
        qtd = int(dados_movimentacao[1])
        idUsuario = dados_movimentacao[2]
        observacao = dados_movimentacao[3] if dados_movimentacao[3] else ""

        if tipo == "saida":
            if qtd > 0:
                qtd *= -1

        res = self.transRepo.inserir_movimentacao(idProd, qtd, idUsuario, observacao)
        if res:
            return True
        else:
            return False

    def exibir_dados(self, current_user):
        produtos = self.listar_produtos()
        if current_user.perfil != "administrador":
            visualizacao = False
        else:
            visualizacao = True
        dados = [
            {
                'id_produto': produto['id'],
                'nome_produto': produto['nome'],
                'valor_unitario': f"R$ {produto['preco']}" if visualizacao else "Informação privada"
            }
            for produto in produtos
        ]
        return dados