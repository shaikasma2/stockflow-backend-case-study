from flask import jsonify

def register_routes(app):

    @app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
    def low_stock_alerts(company_id):
        """
        Returns low stock alerts for a company.

        Assumptions:
        - Threshold is defined per product
        - Recent sales = last 30 days
        - days_until_stockout = current_stock / avg_daily_sales
        """

        alerts = []

        # Mock data (replace with DB queries in real implementation)
        products_data = [
            {
                "product_id": 1,
                "product_name": "Widget A",
                "sku": "WID-001",
                "warehouse": {
                    "id": 101,
                    "name": "Main Warehouse"
                },
                "current_stock": 5,
                "threshold": 20,
                "avg_daily_sales": 1,
                "supplier": {
                    "id": 201,
                    "name": "Supplier Corp",
                    "contact_email": "orders@supplier.com"
                }
            },
            {
                "product_id": 2,
                "product_name": "Widget B",
                "sku": "WID-002",
                "warehouse": {
                    "id": 102,
                    "name": "Secondary Warehouse"
                },
                "current_stock": 50,
                "threshold": 20,
                "avg_daily_sales": 2,
                "supplier": {
                    "id": 202,
                    "name": "ABC Supplies",
                    "contact_email": "sales@abc.com"
                }
            }
        ]

        for product in products_data:

            # Condition 1: Low stock
            if product["current_stock"] >= product["threshold"]:
                continue

            # Condition 2: Must have recent sales
            if product["avg_daily_sales"] <= 0:
                continue

            # Avoid division by zero
            days_until_stockout = product["current_stock"] // product["avg_daily_sales"]

            alerts.append({
                "product_id": product["product_id"],
                "product_name": product["product_name"],
                "sku": product["sku"],
                "warehouse_id": product["warehouse"]["id"],
                "warehouse_name": product["warehouse"]["name"],
                "current_stock": product["current_stock"],
                "threshold": product["threshold"],
                "days_until_stockout": days_until_stockout,
                "supplier": product["supplier"]
            })

        return jsonify({
            "alerts": alerts,
            "total_alerts": len(alerts)
        })