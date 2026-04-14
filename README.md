# Flask Inventory Management System

A simple inventory management system built with Flask, featuring CRUD operations, external API integration with OpenFoodFacts, and a CLI interface.

## Features

- RESTful API for managing inventory items
- Integration with OpenFoodFacts API to fetch product details
- CLI tool for interacting with the API
- Unit tests for validation

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd flask-inventory-system
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Running the Flask App

Start the Flask development server:
```
python app.py
```
The API will be available at `http://localhost:5000`.

### API Endpoints

- `GET /inventory` - Fetch all inventory items
- `GET /inventory/<id>` - Fetch a single item by ID
- `POST /inventory` - Add a new item (JSON body: `{"product_name": "...", "brands": "...", "ingredients_text": "...", "price": 0.0, "stock": 0}`)
- `PATCH /inventory/<id>` - Update an item (JSON body with fields to update)
- `DELETE /inventory/<id>` - Delete an item by ID
- `GET /fetch/<barcode>` - Fetch product details from OpenFoodFacts by barcode

### CLI Usage

With the Flask app running, use the CLI tool:

```
python cli.py add --name "New Product" --brands "Brand" --price 5.99 --stock 20
python cli.py view
python cli.py view-item 1
python cli.py update 1 --price 6.99
python cli.py delete 1
python cli.py find 1234567890123
```

### Running Tests

Run the unit tests:
```
pytest
```

## Project Structure

- `app.py` - Main Flask application
- `cli.py` - CLI interface
- `tests/test_app.py` - Unit tests
- `requirements.txt` - Python dependencies
- `README.md` - This file

## External API

The system integrates with the OpenFoodFacts API to fetch product details by barcode. The `/fetch/<barcode>` endpoint queries `https://world.openfoodfacts.org/api/v0/product/{barcode}.json`.

## License

This project is open source.