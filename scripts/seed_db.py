from llm_service.db.postgres import PostgresManager
from dotenv import load_dotenv

load_dotenv("llm_service/.env")

db = PostgresManager()

schema_script = """
CREATE TABLE IF NOT EXISTS customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100),
    email VARCHAR(100),
    join_date DATE
);

CREATE TABLE IF NOT EXISTS products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10, 2)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    order_date DATE,
    total_amount DECIMAL(10, 2)
);

CREATE TABLE IF NOT EXISTS order_items (
    item_id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    quantity INT,
    unit_price DECIMAL(10, 2)
);

-- Insert Sample Data
INSERT INTO customers (customer_name, email, join_date) VALUES
('Alice Smith', 'alice@example.com', '2023-01-15'),
('Bob Jones', 'bob@example.com', '2023-02-20'),
('Charlie Brown', 'charlie@example.com', '2023-03-10');

INSERT INTO products (product_name, category, price) VALUES
('Laptop', 'Electronics', 1200.00),
('Mouse', 'Electronics', 25.00),
('Coffee Mug', 'Home', 15.00);

INSERT INTO orders (customer_id, order_date, total_amount) VALUES
(1, '2023-04-01', 1225.00),
(2, '2023-04-02', 15.00),
(1, '2023-04-05', 25.00);

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 1200.00),
(1, 2, 1, 25.00),
(2, 3, 1, 15.00),
(3, 2, 1, 25.00);
"""

try:
    print("Seeding database...")
    db.execute_query(schema_script)
    print("Database seeded successfully!")
except Exception as e:
    print(f"Error seeding database: {e}")
