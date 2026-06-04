from pyvis.network import Network
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "password")
)

def graphe_collaborations():
    net = Network(height="750px", width="100%",
                  bgcolor="#1a1a2e", font_color="white")

    with driver.session() as s:
        # Test simple : auteurs et leurs articles
        result = s.run("""
            MATCH (au:Auteur)-[:A_ECRIT]->(a:Article)
            RETURN au.nom, a.titre, a.annee
            LIMIT 50
        """)

        for r in result:
            auteur = r["au.nom"]
            article = r["a.titre"][:30]  # Raccourcir le titre
            
            net.add_node(auteur, color="#e94560", size=20)
            net.add_node(article, color="#0f3460", size=10, shape="box")
            net.add_edge(auteur, article)

    net.save_graph("collaborations.html")
    print("Fichier collaborations.html cree !")

graphe_collaborations()
driver.close()