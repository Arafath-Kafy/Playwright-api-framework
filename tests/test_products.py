from playwright.sync_api import sync_playwright


def test_get_all_products():
    with sync_playwright() as p:

        request_context = p.request.new_context(
            base_url="https://fakestoreapi.com"
        )

        response = request_context.get("/products")

        print(response.json())

        assert response.status == 200