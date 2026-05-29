import pytest
from playwright.sync_api import sync_playwright

from config.config import BASE_URL
from utils.api_client import APIClient


@pytest.fixture(scope="session")
def api_client():

    with sync_playwright() as p:

        request_context = p.request.new_context(
            base_url=BASE_URL
        )

        yield APIClient(request_context)

        request_context.dispose()