import requests
from bs4 import BeautifulSoup
import pandas as pd


def obtener_html(url):
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        return response.text

    print(f"Error al acceder: {response.status_code}")
    return None


def extraer_productos():
    url = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"
    html = obtener_html(url)

    if not html:
        return []

    soup = BeautifulSoup(html, "lxml")
    productos_html = soup.select("article.product_pod")

    productos = []

    for producto in productos_html:
        titulo = producto.select_one("h3 a")
        precio = producto.select_one("p.price_color")
        disponibilidad = producto.select_one("p.instock.availability")
        rating = producto.select_one("p.star-rating")
        link = titulo["href"] if titulo else ""

        productos.append({
            "titulo": titulo["title"] if titulo else "No encontrado",
            "precio": precio.get_text(strip=True) if precio else "No encontrado",
            "disponibilidad": disponibilidad.get_text(strip=True) if disponibilidad else "No encontrado",
            "rating": rating["class"][1] if rating and len(rating["class"]) > 1 else "No encontrado",
            "link": "https://books.toscrape.com/catalogue/category/books/travel_2/" + link
        })

    return productos


def main():
    print("Extrayendo productos...")
    productos = extraer_productos()

    df = pd.DataFrame(productos)
    df.to_csv("productos_books.csv", index=False, encoding="utf-8-sig")

    print("Scraping terminado.")
    print(df)


if __name__ == "__main__":
    main()