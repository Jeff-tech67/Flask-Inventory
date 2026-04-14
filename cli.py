import click
import requests

BASE_URL = 'http://localhost:5000'

@click.group()
def cli():
    """CLI tool to interact with the inventory management API."""
    pass

@cli.command()
@click.option('--name', prompt='Product name', help='Name of the product')
@click.option('--brands', default='', help='Brand of the product')
@click.option('--ingredients', default='', help='Ingredients text')
@click.option('--price', type=float, default=0.0, help='Price of the product')
@click.option('--stock', type=int, default=0, help='Stock quantity')
def add(name, brands, ingredients, price, stock):
    """Add a new inventory item."""
    data = {
        'product_name': name,
        'brands': brands,
        'ingredients_text': ingredients,
        'price': price,
        'stock': stock
    }
    try:
        response = requests.post(f'{BASE_URL}/inventory', json=data, timeout=10)
        if response.status_code == 201:
            click.echo('Item added successfully.')
        else:
            click.echo(f'Error adding item: {response.json().get("error", "Unknown error")}')
    except requests.RequestException as e:
        click.echo(f'Error connecting to API: {e}')

@cli.command()
def view():
    """View all inventory items."""
    try:
        response = requests.get(f'{BASE_URL}/inventory', timeout=10)
        if response.status_code == 200:
            items = response.json()
            if not items:
                click.echo('No items in inventory.')
            else:
                for item in items:
                    click.echo(f"ID: {item['id']}, Name: {item['product_name']}, Price: ${item['price']:.2f}, Stock: {item['stock']}")
        else:
            click.echo('Error fetching inventory.')
    except requests.RequestException as e:
        click.echo(f'Error connecting to API: {e}')

@cli.command()
@click.argument('id', type=int)
def view_item(id):
    """View a specific inventory item by ID."""
    try:
        response = requests.get(f'{BASE_URL}/inventory/{id}', timeout=10)
        if response.status_code == 200:
            item = response.json()
            click.echo(f"ID: {item['id']}")
            click.echo(f"Name: {item['product_name']}")
            click.echo(f"Brands: {item['brands']}")
            click.echo(f"Ingredients: {item['ingredients_text']}")
            click.echo(f"Price: ${item['price']:.2f}")
            click.echo(f"Stock: {item['stock']}")
        else:
            click.echo('Item not found.')
    except requests.RequestException as e:
        click.echo(f'Error connecting to API: {e}')

@cli.command()
@click.argument('id', type=int)
@click.option('--price', type=float, help='New price')
@click.option('--stock', type=int, help='New stock quantity')
def update(id, price, stock):
    """Update an inventory item's price or stock."""
    data = {}
    if price is not None:
        data['price'] = price
    if stock is not None:
        data['stock'] = stock
    if not data:
        click.echo('No updates specified. Use --price or --stock.')
        return
    try:
        response = requests.patch(f'{BASE_URL}/inventory/{id}', json=data, timeout=10)
        if response.status_code == 200:
            click.echo('Item updated successfully.')
        else:
            click.echo(f'Error updating item: {response.json().get("error", "Unknown error")}')
    except requests.RequestException as e:
        click.echo(f'Error connecting to API: {e}')

@cli.command()
@click.argument('id', type=int)
def delete(id):
    """Delete an inventory item by ID."""
    try:
        response = requests.delete(f'{BASE_URL}/inventory/{id}', timeout=10)
        if response.status_code == 200:
            click.echo('Item deleted successfully.')
        else:
            click.echo(f'Error deleting item: {response.json().get("error", "Unknown error")}')
    except requests.RequestException as e:
        click.echo(f'Error connecting to API: {e}')

@cli.command()
@click.argument('barcode')
def find(barcode):
    """Find and display product details from OpenFoodFacts API by barcode."""
    try:
        response = requests.get(f'{BASE_URL}/fetch/{barcode}', timeout=10)
        if response.status_code == 200:
            product = response.json()
            click.echo(f"Name: {product.get('product_name', 'N/A')}")
            click.echo(f"Brands: {product.get('brands', 'N/A')}")
            click.echo(f"Ingredients: {product.get('ingredients_text', 'N/A')}")
        else:
            click.echo('Product not found.')
    except requests.RequestException as e:
        click.echo(f'Error connecting to API: {e}')

if __name__ == '__main__':
    cli()