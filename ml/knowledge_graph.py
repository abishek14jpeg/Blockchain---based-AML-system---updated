# Knowledge Graph Enrichment with Neo4j
from neo4j import GraphDatabase
import pandas as pd

# Connect to Neo4j (update URI, user, password)
driver = GraphDatabase.driver("bolt://localhost:7687", auth=("neo4j", "password"))

# Example: Load entity relations from CSV
df = pd.read_csv('entity_relations.csv')  # columns: src, dst, relation

with driver.session() as session:
    for _, row in df.iterrows():
        session.run(
            "MERGE (a:Entity {id: $src}) MERGE (b:Entity {id: $dst}) MERGE (a)-[:REL {type: $rel}]->(b)",
            src=row['src'], dst=row['dst'], rel=row['relation']
        )
print("Knowledge graph enriched.")
