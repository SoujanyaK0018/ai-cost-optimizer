import uuid

def create_actions(decisions):
    actions = []

    for d in decisions:
        actions.append({
            "id": str(uuid.uuid4()),
            "type": d["type"],
            "message": d["message"],
            "impact": d["impact"],
            "status": "PENDING"
        })

    return actions