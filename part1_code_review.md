\# Part 1: Code Review \& Debugging



\## 🔍 Issues Identified



1\. No input validation  

&#x20;  - The API directly accesses fields like `data\['name']` without checking if they exist.



2\. SKU uniqueness not enforced  

&#x20;  - SKU must be unique, but no validation or DB constraint handling is present.



3\. Multiple commits (not atomic)  

&#x20;  - Product and inventory are committed separately.



4\. No transaction management  

&#x20;  - If inventory creation fails, product remains saved → inconsistent data.



5\. No error handling  

&#x20;  - Any DB or runtime error will crash the API.



6\. Price handling issue  

&#x20;  - Price is taken directly without ensuring it's a valid decimal.



7\. Assumption that `initial\_quantity` always exists  

&#x20;  - Could cause KeyError.



8\. Products tied incorrectly to a single warehouse  

&#x20;  - Business logic says products can exist in multiple warehouses.



\---



\## ⚠️ Impact of Issues



\- Data inconsistency (product exists without inventory)

\- Duplicate SKUs break business rules

\- API crashes due to missing fields

\- Poor user experience due to unclear errors

\- Financial inaccuracies due to bad price handling



\---



\## ✅ Fixed Version



```python

from flask import request, jsonify

from sqlalchemy.exc import IntegrityError



@app.route('/api/products', methods=\['POST'])

def create\_product():

&#x20;   data = request.json



&#x20;   # Validate required fields

&#x20;   required\_fields = \['name', 'sku', 'price', 'warehouse\_id']

&#x20;   for field in required\_fields:

&#x20;       if field not in data:

&#x20;           return {"error": f"{field} is required"}, 400



&#x20;   try:

&#x20;       # Create product

&#x20;       product = Product(

&#x20;           name=data\['name'],

&#x20;           sku=data\['sku'],

&#x20;           price=float(data\['price'])

&#x20;       )



&#x20;       db.session.add(product)

&#x20;       db.session.flush()  # Get product.id without committing



&#x20;       # Create inventory

&#x20;       inventory = Inventory(

&#x20;           product\_id=product.id,

&#x20;           warehouse\_id=data\['warehouse\_id'],

&#x20;           quantity=data.get('initial\_quantity', 0)

&#x20;       )



&#x20;       db.session.add(inventory)



&#x20;       # Commit both together

&#x20;       db.session.commit()



&#x20;       return {"message": "Product created", "product\_id": product.id}, 201



&#x20;   except IntegrityError:

&#x20;       db.session.rollback()

&#x20;       return {"error": "SKU must be unique"}, 400



&#x20;   except Exception as e:

&#x20;       db.session.rollback()

&#x20;       return {"error": str(e)}, 500

Explanation of Fixes
Added input validation to prevent crashes
Used single transaction to ensure atomicity
Used flush() to get product ID before commit
Added error handling for better API stability
Used .get() for optional fields
Enforced SKU uniqueness via exception handling

