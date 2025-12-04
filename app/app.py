from flask import Flask, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user, LoginManager

from app.controllers.report_controller import ReportController
from app.controllers.user_controller import UserController
from app.controllers.stockController import StockController
app = Flask(
    __name__,
    template_folder='views/templates',
    static_folder='views'
)

userController = UserController()
stockController = StockController(current_user)
reportController = ReportController(current_user)

app.secret_key = 'segredo'
login_manager = LoginManager(app)

@login_manager.user_loader
def load_user(user_id):
    return userController.get_user_id(user_id)

# ------------------- LOGIN -------------------
@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'GET':
        return render_template("login.html")  # exibe login no GET

    # POST processa login
    email = request.form['email']
    senha = request.form['senha']

    user = userController.autenticar(email, senha)
    if not user:
        flash('Credenciais inválidas', 'error')
        return render_template("login.html")

    userController.login(user)
    return redirect(url_for('dashboard'))

# ------------------- DASHBOARD -------------------
@app.route('/')
def dashboard():
    if current_user.is_authenticated:
        return render_template('dashboard.html')
    return redirect(url_for('login'))

# ------------------- LOGOUT -------------------
@app.route('/logout', methods=['POST'])
@login_required
def logout():
    userController.logout()
    return redirect(url_for('login'))

# ------------------- OUTRAS ROTAS -------------------
@app.route('/relatorios')
@login_required
def relatorios():
    search = request.args.get('search')
    prod_validade = request.args.get('prod_validade')

    if search:
        produtos = reportController.buscar_relatorio(search)
    else:
        produtos = reportController.listar_movimentacoes()

    if prod_validade:
        produtos = reportController.movimentacoes_por_validade()

    # headers e itens para a tabela
    headers = list(produtos[0].keys()) if produtos else []
    items = [list(p.values()) for p in produtos]


    return render_template("relatorios.html", movimentacoes=items, headers=headers)

@app.route("/relatorio/<int:opcao>", methods=["GET"])
@login_required
def relatorio(opcao):
    controller = ReportController(current_user)
    return controller.gerar_relatorio(opcao)

@app.route('/usuarios')
@login_required
def usuarios():
    if current_user.perfil == "funcionario":
        flash("Seu perfil de funcionário não permite acesso a esta página.", "error")
        return redirect(url_for("dashboard"))

    nome = request.args.get('search')

    if nome:
        users = userController.buscar_por_nome(nome)
    else:
        users = userController.listar_usuarios()

    users = [user.__dict__ for user in users]

    headers = list(users[0].keys()) if users else []
    items = [list(u.values()) for u in users]

    return render_template("usuarios.html", usuarios=items, headers=headers)

@app.route('/estoque', methods=["GET"])
@login_required
def estoque():
    search = request.args.get('search')
    prod_validade = request.args.get('prod_validade')

    # buscar produtos por nome ou não
    if search:
        produtos = stockController.buscar_produto(search)
    else:
        produtos = stockController.listar_produtos()
        # se user = admin converte dados para dicionario


    # mostrar apenas produtos proximos da validade
    if prod_validade:
        produtos = stockController.listar_validade_dos_produtos()

    if produtos and not isinstance(produtos[0], dict):
        produtos = [p.__dict__ for p in produtos]

    #headers e itens para a tabela
    headers = list(produtos[0].keys()) if produtos else []
    items = [list(p.values()) for p in produtos]

    return render_template(
        "estoque.html", produtos=items, headers=headers)


@app.route('/movimentacao',  methods=['POST', 'GET'])
@login_required
def movimentacao():
    #carrega dinamicamente dados para a página
    tipo = request.args.get('tipo')
    dados = stockController.exibir_dados(current_user)

    #GET -- apenas exibe a tela
    if request.method == 'GET':
        return render_template("movimento.html", dados=dados, tipo=tipo)

    # --- adicionando movimentação POST
    id_produto = request.form['produto']
    qtd = request.form['qtd']
    id_usuario = current_user.get_id()
    obs = request.form['obs']
    mov = [id_produto, qtd, id_usuario, obs]

    submit = stockController.adicionar_movimentacao(tipo, mov)

    if submit:
        flash("Movimentação registrada com sucesso", "success")
        return redirect(url_for('relatorios'))
    else:
        flash("Erro ao registrar movimentação", "error")
        return redirect(url_for('relatorios'))

@app.route("/healthz")
def healthz():
    return "OK", 200


if __name__ == '__main__':
    app.run()
