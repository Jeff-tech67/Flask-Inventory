import pytest
from unittest.mock import patch, MagicMock
from app import app, inventory, fetch_product

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_inventory(client):
    response = client.get('/inventory')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) == 3  # Initial mock data

def test_get_item(client):
    response = client.get('/inventory/1')
    assert response.status_code == 200
    data = response.get_json()
    assert data['id'] == 1
    assert data['product_name'] == 'Organic Almond Milk'

def test_get_item_not_found(client):
    response = client.get('/inventory/999')
    assert response.status_code == 404
    data = response.get_json()
    assert 'error' in data

def test_add_item(client):
    new_item = {
        'product_name': 'Test Product',
        'brands': 'Test Brand',
        'ingredients_text': 'Test ingredients',
        'price': 5.99,
        'stock': 10
    }
    response = client.post('/inventory', json=new_item)
    assert response.status_code == 201
    data = response.get_json()
    assert data['id'] == 4  # Next ID
    assert data['product_name'] == 'Test Product'

def test_add_item_invalid(client):
    response = client.post('/inventory', json={})
    assert response.status_code == 400

def test_update_item(client):
    update_data = {'price': 4.99, 'stock': 60}
    response = client.patch('/inventory/1', json=update_data)
    assert response.status_code == 200
    data = response.get_json()
    assert data['price'] == 4.99
    assert data['stock'] == 60

def test_update_item_not_found(client):
    response = client.patch('/inventory/999', json={'price': 1.00})
    assert response.status_code == 404

def test_delete_item(client):
    response = client.delete('/inventory/1')
    assert response.status_code == 200
    # Check if deleted
    response = client.get('/inventory/1')
    assert response.status_code == 404

def test_delete_item_not_found(client):
    response = client.delete('/inventory/999')
    assert response.status_code == 404

@patch('app.requests.get')
def test_fetch_product_success(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'status': 1,
        'product': {
            'product_name': 'Mock Product',
            'brands': 'Mock Brand',
            'ingredients_text': 'Mock ingredients'
        }
    }
    mock_get.return_value = mock_response
    result = fetch_product('123456789')
    assert result['product_name'] == 'Mock Product'
    assert result['brands'] == 'Mock Brand'

@patch('app.requests.get')
def test_fetch_product_not_found(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {'status': 0}
    mock_get.return_value = mock_response
    result = fetch_product('123456789')
    assert result is None

@patch('app.requests.get')
def test_fetch_product_request_error(mock_get):
    from requests import RequestException
    mock_get.side_effect = RequestException('Network error')
    result = fetch_product('123456789')
    assert result is None

def test_fetch_item_endpoint(client):
    with patch('app.fetch_product') as mock_fetch:
        mock_fetch.return_value = {
            'product_name': 'Fetched Product',
            'brands': 'Fetched Brand',
            'ingredients_text': 'Fetched ingredients'
        }
        response = client.get('/fetch/123456789')
        assert response.status_code == 200
        data = response.get_json()
        assert data['product_name'] == 'Fetched Product'

def test_fetch_item_not_found(client):
    with patch('app.fetch_product') as mock_fetch:
        mock_fetch.return_value = None
        response = client.get('/fetch/123456789')
        assert response.status_code == 404