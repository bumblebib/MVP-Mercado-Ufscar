# Instruções para Executar o Projeto Flask 
Este documento contém todas as instruções necessárias para executar o projeto localmente. 

## Pré-requisitos
- Python 3.10+ 
- pip (gerenciador de pacotes Python)

## Em caso de erros: 
Caso durante a instalação ocorra algum erro, é possível executar a aplicação para a avaliação pelo link: https://mercado-ufscar.onrender.com/ .

- Para logar como admin: ana.souza@email.com 
  - senha: senha123 
- Para logar como funcionário: bruno.lima@email.com 
  - senha: senha456

## Instalar as dependências do projeto 
1. Abra o terminal dentro da pasta do seu projeto 
2. Crie um ambiente virtual

Linux/macOS:

``python3 -m venv .venv``

``source .venv/bin/activate``

Windows: 

``python -m venv venv``

``venv\Scripts\activate``

3. Instale os pacotes necessários a partir do arquivo *requirements.txt*: 

``pip install -r requirements.txt``

## Executar o Flask 
Linux / MacOs: 

``export FLASK_APP=app/app.py``

``flask run``

Windows: 

``set FLASK_APP=app/app.py``

``flask run``

A aplicação ficará disponível em: http://127.0.0.1:5000/

--- 
## Executar os testes 
Após o passo 3: ``python3 tests/main_test.py 
``

