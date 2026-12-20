from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from schemas import Aluno, Message

app = FastAPI()


@app.get('/', status_code=HTTPStatus.OK, response_model=Aluno)
def aluno():
    return {
        'matricula': '2024118isinf0020',
        'nome': 'Maria Clara',
    }


@app.get('/ola', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá Mundo!'}


# Exercício da aula: endpoint que retorna "olá mundo" em HTML
@app.get(
    '/exercicio-html',
    status_code=HTTPStatus.OK,
    response_class=HTMLResponse,
)
def exercicio_html():
    return """
    <html>
      <head>
        <title>Nosso olá mundo!</title>
      </head>
      <body>
        <h1>Olá Mundo</h1>
      </body>
    </html>"""
