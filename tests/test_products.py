def test_get_all_products(api_client):

    response = api_client.get("/products")

    response_body = response.json()

    assert response.status == 200
    assert len(response_body) > 0
    assert response_body[0]["title"] is not None