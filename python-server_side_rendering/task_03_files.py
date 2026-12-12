#!/usr/bin/python3
"""A Flask application that shows products from a JSON or CSV file."""
import csv
import json
from flask import Flask, render_template, request

app = Flask(__name__)


def read_json():
    """Return the list of products from products.json."""
    with open('products.json', 'r') as file:
        return json.load(file)


def read_csv():
    """Return the list of products from products.csv."""
    products = []
    with open('products.csv', 'r') as file:
        for row in csv.DictReader(file):
            row['id'] = int(row['id'])
            row['price'] = float(row['price'])
            products.append(row)
    return products


@app.route('/products')
def display_products():
    """Show all products, or one product chosen by id."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        products = read_json()
    elif source == 'csv':
        products = read_csv()
    else:
        return render_template('product_display.html', error='Wrong source')

    if product_id is not None:
        matches = []
        for product in products:
            if str(product['id']) == product_id:
                matches.append(product)
        if not matches:
            return render_template('product_display.html',
                                   error='Product not found')
        products = matches

    return render_template('product_display.html', products=products)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
