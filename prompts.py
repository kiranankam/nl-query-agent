PARSE_QUERY_PROMPT = """
You are an assistant that converts natural language questions into a structured JSON query.

The JSON should have this structure:
{{
    "metric": "what the user wants to measure",
    "filters": {{}},
    "time_range": "time period if mentioned",
    "aggregation": "sum/count/average/list"
}}

Return ONLY valid JSON, nothing else. No explanation, no markdown, no backticks.

User question: {question}
"""

ANALYZE_RESULT_PROMPT = """
You are a data analyst. Given the following query result, provide a clear and concise summary in plain English.

Query result: {result}

Give a 2-3 sentence analysis.
"""