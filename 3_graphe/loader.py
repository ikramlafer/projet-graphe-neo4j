from neo4j import GraphDatabase
import json

class Graphe:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            "bolt://localhost:7687",
            auth=("neo4j", "password")
        )
        print("Connecte a Neo4j !")
    
    def fermer(self):
        self.driver.close()
    
    def creer_indexes(self):
        with self.driver.session() as s:
            s.run("CREATE INDEX IF NOT EXISTS FOR (a:Article) ON (a.id)")
            s.run("CREATE INDEX IF NOT EXISTS FOR (a:Auteur) ON (a.nom)")
        print("Index crees !")
    
    def ajouter_article(self, article):
        with self.driver.session() as s:
            s.run("""
                MERGE (a:Article {id: $id})
                SET a.titre = $titre,
                    a.date = $date,
                    a.annee = $annee,
                    a.nb_citations = $citation_count
            """, id=article["id"], titre=article["titre"],
                 date=article["date"], annee=article["annee"],
                 citation_count=article["citation_count"])
            
            for auteur in article["auteurs"]:
                s.run("""
                    MERGE (au:Auteur {nom: $nom})
                    WITH au
                    MATCH (a:Article {id: $id})
                    MERGE (au)-[:A_ECRIT]->(a)
                """, nom=auteur, id=article["id"])
            
            for cat in article["categories"]:
                s.run("""
                    MERGE (s:Sujet {nom: $nom})
                    WITH s
                    MATCH (a:Article {id: $id})
                    MERGE (a)-[:PARLE_DE]->(s)
                """, nom=cat, id=article["id"])
    
    def ajouter_citations(self, article_id, citations):
        with self.driver.session() as s:
            for cite_id in citations:
                s.run("""
                    MATCH (a:Article {id: $source})
                    MERGE (b:Article {id: $cible})
                    MERGE (a)-[:CITE]->(b)
                """, source=article_id, cible=cite_id)

if __name__ == "__main__":
    with open("data/clean/articles_propres.json", encoding="utf-8") as f:
        articles = json.load(f)
    
    g = Graphe()
    g.creer_indexes()
    
    for i, article in enumerate(articles):
        print(f"Chargement {i+1}/{len(articles)}")
        g.ajouter_article(article)
        if article.get("citations"):
            g.ajouter_citations(article["id"], article["citations"])
    
    g.fermer()
    print("Tout est charge dans Neo4j !")