import pytest

BASE_URL = 'https://jsonplaceholder.typicode.com'

@pytest.fixture(scope='module')
def posts_url():
    return f"{BASE_URL}/posts"

@pytest.fixture(scope='module')
def post_by_id_url():
    def _get_url(post_id):
        return f"{BASE_URL}/posts/{post_id}"
    return _get_url