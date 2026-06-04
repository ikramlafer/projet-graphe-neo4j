import json
import re

def nettoyer(chemin_entree, chemin_sortie):
    with open(chemin_entree, "r", encoding="utf-8") as f:
        articles = json.load(f)
    
    propres = []
    
    for article in articles:
        titre = " ".join(article.get("titre", "").split())
        auteurs = [a.strip() for a in article.get("auteurs", []) if a.strip()]
        date = article.get("date", "")
        
        if not re.match(r"\d{4}-\d{2}-\d{2}", date):
            date = "2000-01-01"
        
        if not titre or not auteurs:
            continue
        
        propres.append({
            "id": article["id"],
            "titre": titre,
            "resume": " ".join(article.get("resume", "").split()),
            "date": date,
            "annee": int(date[:4]),
            "auteurs": auteurs,
            "categories": article.get("categories", []),
            "citation_count": article.get("citation_count", 0),
            "citations": article.get("citations", [])
        })
    
    with open(chemin_sortie, "w", encoding="utf-8") as f:
        json.dump(propres, f, ensure_ascii=False, indent=2)
    
    print(f"{len(propres)} articles propres sauvegardes !")

if __name__ == "__main__":
    nettoyer(
        "data/raw/articles_enrichis.json",
        "data/clean/articles_propres.json"
    )