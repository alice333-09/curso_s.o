# Importa a biblioteca Flask, que permite criar um servidor web em Python
from flask import Flask

# Cria a aplicação Flask (nosso servidor)
# __name__ indica onde está o arquivo principal
app = Flask(__name__)

# Define a rota "/" (página inicial do site)
# Quando alguém acessar essa URL, a função abaixo será executada
@app.route("/")
def home():
    # Retorna o conteúdo que será exibido no navegador
    return "Hello Docker 🚀"

# Inicia o servidor
# host="0.0.0.0" permite acessar fora do container
# port=5000 define a porta onde a aplicação vai rodar
app.run(host="0.0.0.0", port=5000)