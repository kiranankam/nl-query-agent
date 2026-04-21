# Simulates a query engine returning data based on JSON query
def execute_mock_query(query_json: dict) -> dict:
    metric = query_json.get("metric", "").lower()

    if "sales" in metric or "revenue" in metric:
        return {"data": [120000, 95000, 110000, 135000], "label": "Monthly Revenue (INR)", "months": ["Jan", "Feb", "Mar", "Apr"]}
    elif "user" in metric or "customer" in metric:
        return {"data": [340, 420, 390, 510], "label": "Active Users", "months": ["Jan", "Feb", "Mar", "Apr"]}
    elif "order" in metric:
        return {"data": [89, 102, 97, 115], "label": "Orders placed", "months": ["Jan", "Feb", "Mar", "Apr"]}
    else:
        return {"data": [10, 20, 30, 40], "label": metric, "months": ["Jan", "Feb", "Mar", "Apr"]}