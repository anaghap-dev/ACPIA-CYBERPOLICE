from app.core.config import settings


class KnowledgeGraphService:
    def __init__(self):
        self.driver = None
        if settings.neo4j_uri and settings.neo4j_password:
            try:
                from neo4j import AsyncGraphDatabase
                self.driver = AsyncGraphDatabase.driver(
                    settings.neo4j_uri,
                    auth=(settings.neo4j_user, settings.neo4j_password),
                )
            except Exception:
                self.driver = None

    async def sync(self, graph: dict) -> dict:
        if not self.driver:
            return {"status": "disabled", "nodes_synced": 0, "edges_synced": 0}
        try:
            async with self.driver.session() as session:
                for node in graph.get("nodes", []):
                    await session.run(
                        "MERGE (n:Entity {id: $id}) SET n.label = $label, n.type = $type",
                        id=str(node["id"]),
                        label=str(node.get("data", {}).get("label", node["id"])),
                        type=str(node.get("type", "entity")),
                    )
                for edge in graph.get("edges", []):
                    await session.run(
                        "MATCH (a:Entity {id: $source}), (b:Entity {id: $target}) "
                        "MERGE (a)-[r:RELATED_TO {id: $id}]->(b)",
                        id=str(edge["id"]),
                        source=str(edge["source"]),
                        target=str(edge["target"]),
                    )
            return {
                "status": "synced",
                "nodes_synced": len(graph.get("nodes", [])),
                "edges_synced": len(graph.get("edges", [])),
            }
        except Exception as exc:
            return {
                "status": "unavailable",
                "nodes_synced": 0,
                "edges_synced": 0,
                "detail": str(exc),
            }


knowledge_graph_service = KnowledgeGraphService()
