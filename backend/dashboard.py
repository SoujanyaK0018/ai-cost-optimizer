# import streamlit as st
# import requests
# import pandas as pd

# BASE_URL = "http://127.0.0.1:8000"

# st.set_page_config(page_title="AI Cost Optimizer", layout="wide")

# st.title("💰 AI Cost Optimization System")
# st.markdown("### Autonomous AI Agents for Cost Reduction & Risk Prevention")
# st.caption("Simulated enterprise data from procurement, vendor, and finance systems")

# # --- Run Analysis ---
# col1, col2 = st.columns(2)

# with col1:
#     if st.button("🚀 Run Analysis"):
#         res = requests.get(f"{BASE_URL}/run")

#         if res.status_code == 200:
#             st.session_state["data"] = res.json()
#         else:
#             st.error("Backend error! Check API.")

# # --- Show Results ---
# if "data" in st.session_state:
#     data = st.session_state["data"]

#     st.subheader("📊 Detected Financial Leakage")

#     c1, c2 = st.columns(2)

#     with c1:
#         st.metric("Duplicate Payment Loss", f"₹{data['duplicate_loss']}")

#     with c2:
#         st.metric("Vendor Overpricing Loss", f"₹{data['spike_loss']}")

#     # 📈 Breakdown Chart
#     st.subheader("📈 Cost Breakdown")

#     chart_df = pd.DataFrame({
#         "Category": ["Duplicate Loss", "Vendor Overpricing"],
#         "Amount": [data["duplicate_loss"], data["spike_loss"]]
#     })

#     st.bar_chart(chart_df.set_index("Category"))

# # --- Actions ---
# st.subheader("⚡ Recommended Actions")

# res = requests.get(f"{BASE_URL}/actions")

# if res.status_code == 200:
#     actions = res.json()

#     if len(actions) == 0:
#         st.info("Run analysis to generate actions.")

#     for action in actions:
#         cols = st.columns([3, 1, 1])

#         cols[0].write(action["message"])
#         cols[1].write(action["status"])

#         if action["status"] == "PENDING":
#             if cols[2].button("Approve", key=action["id"]):
#                 res = requests.post(f"{BASE_URL}/approve/{action['id']}")

#                 if res.status_code == 200:
#                     st.success("✅ Action Approved!")
#                     # st.rerun()
#                     st.experimental_rerun()
#                 else:
#                     st.warning("Try again")

# # --- Impact ---
# st.subheader("🏆 Total Savings Achieved")
# st.subheader("📐 Cost Calculation")

# st.write(f"""
# Duplicate Loss = ₹{data['duplicate_loss']}

# Vendor Overpricing Loss = ₹{data['spike_loss']}

# Total Savings = ₹{data['duplicate_loss']} + ₹{data['spike_loss']} = ₹{data['duplicate_loss'] + data['spike_loss']}
# """)

# res = requests.get(f"{BASE_URL}/impact")

# if res.status_code == 200:
#     impact = res.json()
#     savings = impact["total_savings"]

#     st.metric("💰 Savings", f"₹{savings}")

#     # 🔮 Prediction
#     st.subheader("🔮 Projected Annual Savings")
#     st.success(f"₹{savings * 12}")

#     # 🔥 FINAL VISUALIZATION (WINNING)
#     st.subheader("📊 Before vs After Optimization")

#     before = savings + 25000  # simulated original loss
#     after = savings

#     compare_df = pd.DataFrame({
#         "Stage": ["Before Optimization", "After Optimization"],
#         "Cost": [before, after]
#     })

#     st.bar_chart(compare_df.set_index("Stage"))
import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Cost Optimizer", layout="wide")

st.title("💰 AI Cost Optimization System")
st.markdown("### Autonomous AI Agents for Cost Reduction & Risk Prevention")
st.caption("Simulated enterprise data from procurement, vendor, and finance systems")

# --- Run Analysis ---
col1, col2 = st.columns(2)

with col1:
    if st.button("🚀 Run Analysis"):
        res = requests.get(f"{BASE_URL}/run")

        if res.status_code == 200:
            st.session_state["data"] = res.json()
        else:
            st.error("Backend error! Check API.")

# --- Show Results ---
if "data" in st.session_state:
    data = st.session_state["data"]

    st.subheader("📊 Detected Financial Leakage")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Duplicate Payment Loss", f"₹{data['duplicate_loss']}")

    with c2:
        st.metric("Vendor Overpricing Loss", f"₹{data['spike_loss']}")

    # 📈 Breakdown Chart
    st.subheader("📈 Cost Breakdown")

    chart_df = pd.DataFrame({
        "Category": ["Duplicate Loss", "Vendor Overpricing"],
        "Amount": [data["duplicate_loss"], data["spike_loss"]]
    })

    st.bar_chart(chart_df.set_index("Category"))

    # 📐 Cost Calculation (FIXED)
    st.subheader("📐 Cost Calculation")

    total = data['duplicate_loss'] + data['spike_loss']

    st.write(f"""
Duplicate Loss = ₹{data['duplicate_loss']}

Vendor Overpricing Loss = ₹{data['spike_loss']}

Total Savings = ₹{data['duplicate_loss']} + ₹{data['spike_loss']} = ₹{total}
""")

# --- Actions ---
st.subheader("⚡ Recommended Actions")

res = requests.get(f"{BASE_URL}/actions")

if res.status_code == 200:
    actions = res.json()

    if len(actions) == 0:
        st.info("Run analysis to generate actions.")

    for action in actions:
        cols = st.columns([3, 1, 1])

        cols[0].write(action["message"])
        cols[1].write(action["status"])

        if action["status"] == "PENDING":
            if cols[2].button("Approve", key=f"approve_{action['id']}"):
                res = requests.post(f"{BASE_URL}/approve/{action['id']}")

                if res.status_code == 200:
                    st.success("✅ Approved")
                    # st.rerun()
                    st.experimental_rerun()

            if cols[2].button("Reject", key=f"reject_{action['id']}"):
                res = requests.post(f"{BASE_URL}/reject/{action['id']}")

                if res.status_code == 200:
                    st.warning("❌ Rejected")
                    # st.rerun()
                    st.experimental_rerun()

# --- Impact ---
st.subheader("🏆 Total Savings Achieved")

res = requests.get(f"{BASE_URL}/impact")

if res.status_code == 200:
    impact = res.json()
    savings = impact["total_savings"]

    st.metric("💰 Savings", f"₹{savings}")

    # 🔮 Projection
    st.subheader("🔮 Projected Annual Savings")
    st.success(f"₹{savings * 12}")

    # 📊 Final Visualization
    st.subheader("📊 Before vs After Optimization")

    before = savings + 25000
    after = savings

    compare_df = pd.DataFrame({
        "Stage": ["Before Optimization", "After Optimization"],
        "Cost": [before, after]
    })

    st.bar_chart(compare_df.set_index("Stage"))

# --- Audit Trail ---
st.subheader("📜 Audit Trail")

try:
    res = requests.get(f"{BASE_URL}/history")

    if res.status_code == 200:
        history = res.json()

        if len(history) > 0:
            df = pd.DataFrame(history)
            st.dataframe(df)
        else:
            st.info("No actions taken yet")

except:
    st.error("Backend not reachable")