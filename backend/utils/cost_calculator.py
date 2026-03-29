def calculate_duplicate_loss(duplicates):
    return int(duplicates["amount"].sum())

def calculate_spike_loss(spikes):
    return int(spikes["spike"].sum())