\# Part 2: Database Design



\## 🧱 Schema Design (SQL)



\### Companies

CREATE TABLE companies (

&#x20;   id SERIAL PRIMARY KEY,

&#x20;   name VARCHAR(255) NOT NULL,

&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



\### Warehouses

CREATE TABLE warehouses (

&#x20;   id SERIAL PRIMARY KEY,

&#x20;   company\_id INT NOT NULL REFERENCES companies(id),

&#x20;   name VARCHAR(255) NOT NULL,

&#x20;   location VARCHAR(255),

&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



\### Products

CREATE TABLE products (

&#x20;   id SERIAL PRIMARY KEY,

&#x20;   name VARCHAR(255) NOT NULL,

&#x20;   sku VARCHAR(100) UNIQUE NOT NULL,

&#x20;   price DECIMAL(10,2) NOT NULL,

&#x20;   product\_type VARCHAR(50), -- normal / bundle

&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



\### Inventory (per warehouse)

CREATE TABLE inventory (

&#x20;   id SERIAL PRIMARY KEY,

&#x20;   product\_id INT REFERENCES products(id),

&#x20;   warehouse\_id INT REFERENCES warehouses(id),

&#x20;   quantity INT DEFAULT 0,

&#x20;   UNIQUE(product\_id, warehouse\_id)

);



\### Suppliers

CREATE TABLE suppliers (

&#x20;   id SERIAL PRIMARY KEY,

&#x20;   name VARCHAR(255) NOT NULL,

&#x20;   contact\_email VARCHAR(255)

);



\### Product-Supplier Mapping (Many-to-Many)

CREATE TABLE product\_suppliers (

&#x20;   product\_id INT REFERENCES products(id),

&#x20;   supplier\_id INT REFERENCES suppliers(id),

&#x20;   PRIMARY KEY (product\_id, supplier\_id)

);



\### Inventory Logs (Track Changes)

CREATE TABLE inventory\_logs (

&#x20;   id SERIAL PRIMARY KEY,

&#x20;   product\_id INT,

&#x20;   warehouse\_id INT,

&#x20;   change INT,

&#x20;   reason VARCHAR(255),

&#x20;   created\_at TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);



\### Product Bundles

CREATE TABLE product\_bundles (

&#x20;   bundle\_id INT REFERENCES products(id),

&#x20;   product\_id INT REFERENCES products(id),

&#x20;   quantity INT NOT NULL,

&#x20;   PRIMARY KEY (bundle\_id, product\_id)

);



Missing Requirements (Questions to Ask)

Is SKU unique globally or per company?

Can a product have multiple suppliers or just one?

How is "low stock threshold" defined and stored?

What qualifies as "recent sales activity" (time window)?

Can warehouses transfer inventory between each other?

Should inventory logs include user/action metadata?

Are bundles recursive (bundle inside bundle)?

🧠 Design Decisions \& Justifications

1\. Separate Inventory Table

Allows same product in multiple warehouses

Supports scalability and flexibility

2\. Unique Constraint on (product\_id, warehouse\_id)

Prevents duplicate inventory rows

Ensures clean data

3\. Many-to-Many (Products ↔ Suppliers)

Real-world scenario: multiple suppliers per product

4\. Inventory Logs Table

Enables tracking stock changes over time

Useful for auditing and analytics

5\. Product Bundles Table

Supports composite products (kits, combos)

6\. Indexing Strategy (Implicit)

SKU indexed via UNIQUE constraint

Foreign keys improve join performance

7\. Decimal Price Type

Prevents floating-point inaccuracies in financial data





