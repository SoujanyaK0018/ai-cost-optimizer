def generate_decisions(dup_loss, spike_loss):
    dup_loss = int(dup_loss)
    spike_loss = int(spike_loss)

    decisions = []

    if dup_loss > 0:
        decisions.append({
            "type": "duplicate",
            "message": f"Recover ₹{dup_loss}",
            "impact": dup_loss
        })

    if spike_loss > 0:
        decisions.append({
            "type": "vendor_switch",
            "message": f"Save ₹{spike_loss}",
            "impact": spike_loss
        })

    return decisions