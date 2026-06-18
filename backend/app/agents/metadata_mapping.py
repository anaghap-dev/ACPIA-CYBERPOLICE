class MetadataMappingAgent:
    name = "Metadata Mapping Agent"

    async def run(self, records: list[dict]) -> dict:
        nodes = {}
        edges = []
        def add_node(node_id, label, kind):
            nodes[node_id] = {"id": node_id, "data": {"label": label, "kind": kind}, "type": "default"}
        for record in records:
            evidence_id = f"evidence:{record['id']}"
            add_node(evidence_id, record.get("source", "Evidence"), "evidence")
            for key, values in record.get("entities", {}).items():
                for value in values:
                    entity_id = f"{key}:{value}"
                    add_node(entity_id, value, key)
                    edges.append({"id": f"{evidence_id}->{entity_id}", "source": evidence_id, "target": entity_id, "label": key})
            for key in ["device", "ip", "account", "location"]:
                value = record.get("metadata", {}).get(key)
                if value:
                    metadata_id = f"metadata:{key}:{value}"
                    add_node(metadata_id, value, key)
                    edges.append({"id": f"{evidence_id}->{metadata_id}", "source": evidence_id, "target": metadata_id, "label": key})
        return {"nodes": list(nodes.values()), "edges": edges}
