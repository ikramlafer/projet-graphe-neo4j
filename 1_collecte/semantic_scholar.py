import requests
import json
import time

def get_citations(arxiv_id):
    url = f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{arxiv_id}"
    params = {"fields": "title,citationCount,citations,references"}
    time.sleep(1)
    
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def enrichir_articles(chemin_fichier):
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        articles = json.load(f)
    
    for i, article in enumerate(articles):
        print(f"Enrichissement {i+1}/{len(articles)} : {article['id']}")
        data = get_citations(article["id"])
        
        if data:
            article["citation_count"] = data.get("citationCount", 0)
            article["citations"] = [
                c["paperId"] for c in data.get("citations", [])
                if c.get("paperId")
            ]
        else:
            article["citation_count"] = 0
            article["citations"] = []
    
    with open("data/raw/articles_enrichis.json", "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    
    print("Enrichissement termine !")

if __name__ == "__main__":
    enrichir_articles("data/raw/articles_arxiv.json")