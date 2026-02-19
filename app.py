import os
from flask import Flask, jsonify
from pytrends.request import TrendReq
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_trending_products():
    pytrends = TrendReq()
    trending = pytrends.trending_searches(pn="united_kingdom")
    return trending[0].tolist()[:5]

def generate_content(product):
    prompt = f"""
    Write a high-converting affiliate style blog post about: {product}.
    Include benefits, use cases, and persuasive call to action.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

@app.route("/")
def home():
    products = get_trending_products()
    content = {p: generate_content(p) for p in products}
    return jsonify(content)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
