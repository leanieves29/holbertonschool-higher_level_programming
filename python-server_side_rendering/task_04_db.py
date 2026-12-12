#!/usr/bin/python3
"""A Flask application that shows products from JSON, CSV or SQLite."""
import csv
import json
import sqlite3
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


def read_sql():
    """Return the list of products from products.db."""
    conn = sqlite3.connect('products.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, category, price FROM Products')
    products = []
    for row in cursor.fetchall():
        products.append(dict(row))
    conn.close()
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
    elif source == 'sql':
        try:
            products = read_sql()
        except sqlite3.Error:
            return render_template('product_display.html',
                                   error='Database error')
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
