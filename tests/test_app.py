from http import HTTPStatus

from fastapi.testclient import TestClient

from main import app


def test_root_deve_retornar_dados_do_aluno():
    client = TestClient(app)

    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'matricula': '2024118isinf0020',
        'nome': 'Maria Clara',
    }


def test_ola_deve_retornar_ola_mundo():
    client = TestClient(app)

    response = client.get('/ola')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá Mundo!'}


def test_exercicio_html_deve_retornar_ola_mundo_em_html():
    client = TestClient(app)

    response = client.get('/exercicio-html')

    assert response.status_code == HTTPStatus.OK
    assert response.headers['content-type'].startswith('text/html')
    assert '<h1>Olá Mundo</h1>' in response.text
