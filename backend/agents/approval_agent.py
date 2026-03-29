from db.storage import actions_db, storage

# def approve_action(action_id):
#     for action in actions_db:
#         if action["id"] == action_id:
#             action["status"] = "APPROVED"
#             storage["total_savings"] += int(action["impact"])
#             return action, storage["total_savings"]

#     return None, storage["total_savings"]
# def approve_action(action_id, approve=True):
#     for action in actions_db:
#         if action["id"] == action_id:
#             if approve:
#                 action["status"] = "APPROVED"
#                 storage["total_savings"] += action["impact"]
#             else:
#                 action["status"] = "REJECTED"

#             return action, storage["total_savings"]

#     return None, 0
from db.storage import actions_db, storage
from datetime import datetime

def approve_action(action_id, approve=True):
    for action in actions_db:
        if action["id"] == action_id:
            if approve:
                action["status"] = "APPROVED"
                storage["total_savings"] += action["impact"]
            else:
                action["status"] = "REJECTED"

            # 🔥 AUDIT LOG
            storage["history"].append({
                "id": action["id"],
                "status": action["status"],
                "impact": action["impact"],
                "time": str(datetime.now())
            })

            return action, storage["total_savings"]

    return None, 0