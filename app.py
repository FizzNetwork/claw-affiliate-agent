import os
import requests
from flask import Flask, jsonify
from bs4 import BeautifulSoup
import openai

app = Flask(__name__)

openai.api_key = os.getenv("OPENAI_API_KEY")

def get_trending_products():
    url = "https://www.amazon.co.uk/gp/bestsellers"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    items = soup.select(".zg-item-immersion")[:5]
    products = []

    for item in items:
        title = item.select_one(".p13n-sc-truncate").text.strip()
        products.append(title)

    return products

def generate_content(product):
    prompt = f"Write a persuasive affiliate blog post for: {product}"
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]

@app.route("/")
def home():
    products = get_trending_products()
    content = {p: generate_content(p) for p in products}
    return jsonify(content)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
