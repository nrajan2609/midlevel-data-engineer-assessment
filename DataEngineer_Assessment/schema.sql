CREATE TABLE customers (
  customer_id VARCHAR PRIMARY KEY,
  customer_name VARCHAR,
  email VARCHAR,
  region VARCHAR,
  join_date TIMESTAMP,
  loyalty_points BIGINT
);

CREATE TABLE products (
  product_id VARCHAR PRIMARY KEY,
  product_name VARCHAR,
  category VARCHAR,
  price DOUBLE
);

CREATE TABLE transactions (
  transaction_id VARCHAR PRIMARY KEY,
  customer_id VARCHAR,
  product_id VARCHAR,
  quantity DOUBLE,
  discount DOUBLE,
  date TIMESTAMP,
  region VARCHAR,
  total_value DOUBLE,
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
  FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE INDEX idx_transactions_date ON transactions(date);
CREATE INDEX idx_transactions_total_value ON transactions(total_value);
CREATE INDEX idx_customers_region ON customers(region);