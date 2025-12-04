from flask import Flask, Response
from prometheus_client import Counter, generate_latest

app = Flask(__name__)
VOTOS = Counter('app_votos_total', 'Total de votos computados', ['opcao'])

@app.route('/')
def home():
    return "Sistema de Votação<br>Vote acessando: /votar/a ou /votar/b<br>"

@app.route('/votar/<opcao>')
def votar(opcao):
    if opcao.lower() in ['a', 'b']:
        VOTOS.labels(opcao=opcao.lower()).inc()
        return f"Voto computado para: {opcao.upper()}!"
    return "Opção inválida! Tente A ou B.", 400

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
