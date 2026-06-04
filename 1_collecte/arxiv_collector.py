import requests
import xml.etree.ElementTree as ET
import json
import os

def collecter_articles(sujet, nb_articles=100):
    url = "http://export.arxiv.org/api/query"
    params = {
        "search_query": f"all:{sujet}",
        "start": 0,
        "max_results": nb_articles
    }
    
    print(f"Recherche en cours pour : {sujet}")
    response = requests.get(url, params=params)
    root = ET.fromstring(response.content)
    namespace = "{http://www.w3.org/2005/Atom}"
    
    articles = []
    for entry in root.findall(f"{namespace}entry"):
        article = {
            "id": entry.find(f"{namespace}id").text.split("/abs/")[-1],
            "titre": entry.find(f"{namespace}title").text.strip(),
            "resume": entry.find(f"{namespace}summary").text.strip(),
            "date": entry.find(f"{namespace}published").text[:10],
            "auteurs": [
                a.find(f"{namespace}name").text
                for a in entry.findall(f"{namespace}author")
            ],
            "categories": [
                c.get("term")
                for c in entry.findall(f"{namespace}category")
            ]
        }
        articles.append(article)
    
    print(f"{len(articles)} articles collectes !")
    return articles

if __name__ == "__main__":
    os.makedirs("data/raw", exist_ok=True)
    
    articles = collecter_articles("graph neural network", 100)
    
    with open("data/raw/articles_arxiv.json", "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    
    print("Sauvegarde terminee : data/raw/articles_arxiv.json")