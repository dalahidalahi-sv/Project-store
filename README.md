# Project Store

## Overview

This project is a Python application
designed to manage products in a store.

It helps users add, display, update, delete,
and purchase products while managing
the store's inventory.

## Features

- Add new products.
- Display available products.
- Purchase products using their IDs.
- Check available product quantities.
- Calculate the total value of the inventory.
- Update product prices and quantities.
- Delete products.

## Technologies

- Python
- SQLAlchemy
- SQLite
- SQL

## Project Structure

```text
Project_store/
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── session_database.py
│   └── store.db
│
├── services/
│   ├── __init__.py
│   └── store_services.py
│
├── .gitignore
├── __init__.py
├── main.py
└── README.md
```

## Requirements

- Python 3.10 or higher
- SQLAlchemy

## Installation

Install the required dependency:
```bash
python -m pip install SQLAlchemy
```

## Usage

To run the application, use the following command:
```bash
python main.py
```

## Future Improvements

- Add input validation for product prices and quantities.
- Improve error handling for database operations.
- Add a purchase history to track product transactions.