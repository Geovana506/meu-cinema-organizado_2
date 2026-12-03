
def obter_token(client):
    client.post(
        "/usuarios/",
        json={
            "nome": "Usuário de Teste",
            "email": "teste@example.com",
            "senha": "senha123",
        },
    )

    resposta = client.post(
        "/usuarios/login",
        data={
            "username": "teste@example.com",
            "password": "senha123",
        },
    )

    return resposta.json()["access_token"]


def obter_cabecalho(client):
    token = obter_token(client)
    return {"Authorization": f"Bearer {token}"}


def dados_filme():
    return {
        "titulo": "Interestelar",
        "diretor": "Christopher Nolan",
        "ano": 2014,
        "genero": "Ficção científica",
        "duracao_minutos": 169,
        "assistido": False,
    }


def test_listar_filmes_vazio(client):
    cabecalho = obter_cabecalho(client)

    resposta = client.get("/filmes/", headers=cabecalho)

    assert resposta.status_code == 200
    assert resposta.json() == []


def test_criar_filme(client):
    cabecalho = obter_cabecalho(client)

    resposta = client.post(
        "/filmes/",
        json=dados_filme(),
        headers=cabecalho,
    )

    assert resposta.status_code == 201
    assert resposta.json()["titulo"] == "Interestelar"


def test_buscar_filme(client):
    cabecalho = obter_cabecalho(client)

    criado = client.post(
        "/filmes/",
        json=dados_filme(),
        headers=cabecalho,
    )

    filme_id = criado.json()["id"]

    resposta = client.get(
        f"/filmes/{filme_id}",
        headers=cabecalho,
    )

    assert resposta.status_code == 200
    assert resposta.json()["id"] == filme_id


def test_atualizar_filme(client):
    cabecalho = obter_cabecalho(client)

    criado = client.post(
        "/filmes/",
        json=dados_filme(),
        headers=cabecalho,
    )

    filme_id = criado.json()["id"]

    resposta = client.patch(
        f"/filmes/{filme_id}",
        json={"assistido": True},
        headers=cabecalho,
    )

    assert resposta.status_code == 200
    assert resposta.json()["assistido"] is True


def test_excluir_filme(client):
    cabecalho = obter_cabecalho(client)

    criado = client.post(
        "/filmes/",
        json=dados_filme(),
        headers=cabecalho,
    )

    filme_id = criado.json()["id"]

    resposta = client.delete(
        f"/filmes/{filme_id}",
        headers=cabecalho,
    )

    assert resposta.status_code == 204


def test_filme_nao_encontrado(client):
    cabecalho = obter_cabecalho(client)

    resposta = client.get("/filmes/9999", headers=cabecalho)

    assert resposta.status_code == 404


def test_nao_permite_acesso_sem_token(client):
    resposta = client.get("/filmes/")

    assert resposta.status_code == 401


def test_nao_permite_filme_duplicado(client):
    cabecalho = obter_cabecalho(client)
    filme = dados_filme()

    primeira = client.post(
        "/filmes/",
        json=filme,
        headers=cabecalho,
    )

    segunda = client.post(
        "/filmes/",
        json=filme,
        headers=cabecalho,
    )

    assert primeira.status_code == 201
    assert segunda.status_code == 409


def test_filtrar_filmes_por_assistido(client):
    cabecalho = obter_cabecalho(client)

    filme = dados_filme()
    filme["assistido"] = True

    client.post(
        "/filmes/",
        json=filme,
        headers=cabecalho,
    )

    resposta = client.get(
        "/filmes/?assistido=true",
        headers=cabecalho,
    )

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1
    assert resposta.json()[0]["assistido"] is True
