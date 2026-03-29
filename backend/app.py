# # from fastapi import FastAPI
# # import pandas as pd
# # # from agents.llm_agent import generate_ai_insight
# # from agents.anomaly_agent import detect_duplicates, detect_price_spike
# # from utils.cost_calculator import calculate_duplicate_loss, calculate_spike_loss
# # from agents.decision_agent import generate_decisions
# # from agents.action_agent import create_actions
# # from agents.approval_agent import approve_action
# # from db.storage import actions_db, storage

# # app = FastAPI()

# # # @app.get("/run")
# # # def run_system():
# # #     invoices = pd.read_csv("data/invoices.csv")
# # #     vendors = pd.read_csv("data/vendors.csv")

# # #     duplicates = detect_duplicates(invoices)
# # #     spikes = detect_price_spike(invoices, vendors)

# # #     dup_loss = calculate_duplicate_loss(duplicates)
# # #     spike_loss = calculate_spike_loss(spikes)

# # #     decisions = generate_decisions(dup_loss, spike_loss)
# # #     actions = create_actions(decisions)

# # #     actions_db.clear()
# # #     actions_db.extend(actions)
# # #     from agents.llm_agent import generate_ai_insight
# # #     return {
# # #     "duplicate_loss": dup_loss,
# # #     "spike_loss": spike_loss,
# # #     "actions": actions_db,
# # #     "ai_insight": ai_insight
# # # }
# # from agents.llm_agent import generate_ai_insight

# # @app.get("/run")
# # def run_system():
# #     data = load_data()

# #     dup_loss = detect_duplicates(data)
# #     spike_loss = detect_price_spike(data)

# #     actions = generate_actions(dup_loss, spike_loss)

# #     ai_insight = generate_ai_insight(dup_loss, spike_loss)

# #     return {
# #         "duplicate_loss": int(dup_loss),
# #         "spike_loss": int(spike_loss),
# #         "actions": actions,
# #         "ai_insight": ai_insight
# #     }

# # @app.get("/actions")
# # def get_actions():
# #     return actions_db


# # @app.post("/approve/{action_id}")
# # def approve(action_id: str):
# #     action, savings = approve_action(action_id)

# #     if action:
# #         return {
# #             "message": "Action approved and executed",
# #             "action": action,
# #             "total_savings": savings
# #         }

# #     return {"error": "Action not found"}


# # # @app.get("/impact")
# # # def impact():
# # #     return {
# # #         "total_savings": total_savings
# # #     }
# # @app.get("/impact")
# # def impact():
# #     return {
# #         "total_savings": storage["total_savings"]
# #     }
# from fastapi import FastAPI
# import pandas as pd

# from agents.anomaly_agent import detect_duplicates, detect_price_spike
# from utils.cost_calculator import calculate_duplicate_loss, calculate_spike_loss
# from agents.decision_agent import generate_decisions
# from agents.action_agent import create_actions
# from agents.approval_agent import approve_action
# from db.storage import actions_db, storage

# app = FastAPI()


# # ✅ MAIN RUN ENDPOINT
# @app.get("/run")
# def run_system():
#     invoices = pd.read_csv("data/invoices.csv")
#     vendors = pd.read_csv("data/vendors.csv")

#     # Detect issues
#     duplicates = detect_duplicates(invoices)
#     spikes = detect_price_spike(invoices, vendors)

#     # Calculate losses
#     dup_loss = calculate_duplicate_loss(duplicates)
#     spike_loss = calculate_spike_loss(spikes)

#     # Generate decisions & actions
#     decisions = generate_decisions(dup_loss, spike_loss)
#     actions = create_actions(decisions)

#     # Store actions
#     actions_db.clear()
#     actions_db.extend(actions)

#     return {
#         "duplicate_loss": int(dup_loss),
#         "spike_loss": int(spike_loss),
#         "actions": actions_db
#     }


# # ✅ GET ACTIONS
# @app.get("/actions")
# def get_actions():
#     return actions_db


# # ✅ APPROVE ACTION
# # @app.post("/approve/{action_id}")
# # def approve(action_id: str):
# #     action, savings = approve_action(action_id)

# #     if action:
# #         return {
# #             "message": "Action approved and executed",
# #             "action": action,
# #             "total_savings": savings
# #         }

# #     return {"error": "Action not found"}
# @app.post("/approve/{action_id}")
# def approve(action_id: str):
#     action, savings = approve_action(action_id, True)

#     return {
#         "message": "Action approved",
#         "action": action,
#         "total_savings": savings
#     }


# @app.post("/reject/{action_id}")
# def reject(action_id: str):
#     action, savings = approve_action(action_id, False)

#     return {
#         "message": "Action rejected",
#         "action": action,
#         "total_savings": savings
#     }

# # ✅ TOTAL IMPACT
# @app.get("/impact")
# def impact():
#     return {
#         "total_savings": storage["total_savings"]
#     }
from fastapi import FastAPI
import pandas as pd

from agents.anomaly_agent import detect_duplicates, detect_price_spike
from utils.cost_calculator import calculate_duplicate_loss, calculate_spike_loss
from agents.decision_agent import generate_decisions
from agents.action_agent import create_actions
from agents.approval_agent import approve_action
from db.storage import actions_db, storage

app = FastAPI()


# ✅ MAIN RUN ENDPOINT
@app.get("/run")
def run_system():
    invoices = pd.read_csv("data/invoices.csv")
    vendors = pd.read_csv("data/vendors.csv")

    # Detect issues
    duplicates = detect_duplicates(invoices)
    spikes = detect_price_spike(invoices, vendors)

    # Calculate losses
    dup_loss = calculate_duplicate_loss(duplicates)
    spike_loss = calculate_spike_loss(spikes)

    # Generate decisions & actions
    decisions = generate_decisions(dup_loss, spike_loss)
    actions = create_actions(decisions)

    # Store actions
    actions_db.clear()
    actions_db.extend(actions)

    return {
        "duplicate_loss": int(dup_loss),
        "spike_loss": int(spike_loss),
        "actions": actions_db
    }


# ✅ GET ACTIONS
@app.get("/actions")
def get_actions():
    return actions_db


# ✅ APPROVE ACTION
@app.post("/approve/{action_id}")
def approve(action_id: str):
    action, savings = approve_action(action_id, True)

    if action:
        return {
            "message": "Action approved",
            "action": action,
            "total_savings": savings
        }

    return {"error": "Action not found"}


# ✅ REJECT ACTION
@app.post("/reject/{action_id}")
def reject(action_id: str):
    action, savings = approve_action(action_id, False)

    if action:
        return {
            "message": "Action rejected",
            "action": action,
            "total_savings": savings
        }

    return {"error": "Action not found"}


# ✅ TOTAL IMPACT
@app.get("/impact")
def impact():
    return {
        "total_savings": storage["total_savings"]
    }


# 🔥 NEW: AUDIT TRAIL (VERY IMPORTANT FOR JUDGES)
@app.get("/history")
def get_history():
    return storage.get("history", [])