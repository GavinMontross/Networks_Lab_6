import matplotlib.pyplot as plt
from csma_node import Node

# --- SIMULATION CONSTANTS ---
CW_MIN = 15
CW_MAX = 1023
SIMULATION_SLOTS = 100000

# Timings (in slots) based on Lect08a
DIFS = 2
SIFS = 1
DATA_TIME = 10
ACK_TIME = 1

# Total time occupied by a SUCCESSFUL transmission
T_SUCCESS = DATA_TIME + SIFS + ACK_TIME
# Total time occupied by a COLLISION (just the data part)
T_COLLISION = DATA_TIME

def run_simulation(num_nodes):
    """
    Runs the CSMA/CA simulation for a specific number of nodes.
    Returns the total network throughput (ratio of useful time / total time).
    """
    
    # Initialize nodes
    nodes = [Node(CW_MIN, CW_MAX) for _ in range(num_nodes)]
    
    # Global state variables
    medium_busy_until = 0 # If current_time < this, medium is busy
    total_successful_data_slots = 0 # To calculate throughput later
    
    # --- MAIN SIMULATION LOOP ---
    for t in range(SIMULATION_SLOTS):
        
        # 1. Check Channel State
        # TODO: If t < medium_busy_until, the channel is frozen.
        # Continue to next slot.
        # --- YOUR CODE HERE ---
        if (t < medium_busy_until):
            continue
        
        
        # 2. Node Logic (Sensing & Countdown)
        transmitting_nodes = []
        
        for node in nodes:
            # If node is idle, start a new packet (DIFS wait + Backoff)
            if not node.is_waiting:
                node.start_backoff()
                # Note: In a full sim, we'd wait DIFS here. 
                # For simplicity, you can incorporate DIFS into start_backoff 
                # or just assume immediate backoff start for this lab.
            
            # TODO: Decrement backoff_counter.
            # If counter reaches 0, add node to transmitting_nodes list.
            # --- YOUR CODE HERE ---
            # Decrement counter
            if node.backoff_counter > 0:
                node.backoff_counter -= 1
            
            # If counter hits 0, they attempt to transmit NOW
            if node.backoff_counter == 0:
                transmitting_nodes.append(node)
            

        # 3. Collision Detection & Handling
        if len(transmitting_nodes) == 1:
            # --- SUCCESS CASE ---
            winner = transmitting_nodes[0]
            winner.on_success()
            
            # TODO: Lock the medium for T_SUCCESS slots.
            medium_busy_until = t + T_SUCCESS
            # TODO: Add DATA_TIME to total_successful_data_slots.
            total_successful_data_slots += DATA_TIME
            pass

        elif len(transmitting_nodes) > 1:
            # --- COLLISION CASE ---
            for node in transmitting_nodes:
                node.on_collision()
            
            # TODO: Lock the medium for T_COLLISION slots.
            medium_busy_until = t + T_COLLISION
            
            
    # 4. Calculate Throughput
    # Throughput = (Total slots used for successful Data) / Total Simulation Slots
    throughput = total_successful_data_slots / SIMULATION_SLOTS
    return throughput


# --- EXPERIMENTATION & PLOTTING ---
if __name__ == "__main__":
    node_counts = [2, 5, 10, 15, 20, 30]
    throughput_results = []

    print("Running Option A Simulation...")
    
    for n in node_counts:
        tp = run_simulation(n)
        throughput_results.append(tp)
        print(f"Nodes: {n}, Throughput: {tp:.4f}")

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(node_counts, throughput_results, marker='o', linestyle='-')
    plt.xlabel('Number of Nodes')
    plt.ylabel('Network Throughput (normalized)')
    plt.title('CSMA/CA Throughput Analysis')
    plt.grid(True)
    plt.show()