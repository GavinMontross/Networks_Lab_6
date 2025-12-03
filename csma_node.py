import random

class Node:
    def __init__(self, cw_min, cw_max):
        """
        Initializes a Wi-Fi station node.
        """
        self.cw_min = cw_min
        self.cw_max = cw_max
        
        # Current Contention Window size
        self.cw = cw_min 
        
        # The current backoff counter value (0 means ready to transmit)
        self.backoff_counter = 0
        
        # Simulation state: Is this node currently waiting/backing off?
        # If False, it means the node is idle or just finished a packet.
        self.is_waiting = False 
        
        # Total packets successfully sent by this node
        self.successful_packets = 0

    def start_backoff(self):
        """
        Starts a new backoff procedure.
        TODO: Set is_waiting to True.
        TODO: Choose a random backoff_counter between [0, self.cw].
        """
        # --- YOUR CODE HERE ---
        self.is_waiting = True
        self.backoff_counter = random.randint(0, self.cw)
        return

    def on_collision(self):
        """
        Called when a collision occurs.
        TODO: Double the CW (up to cw_max).
        TODO: Reset is_waiting to False (so it will restart backoff next time).
        """
        # --- YOUR CODE HERE ---
        self.cw = min(self.cw * 2, self.cw_max)
        self.is_waiting = False
        return

    def on_success(self):
        """
        Called when a transmission is successful.
        TODO: Reset CW to cw_min.
        TODO: Increment successful_packets.
        TODO: Reset is_waiting to False.
        """
        # --- YOUR CODE HERE ---
        self.cw = self.cw_min
        self.successful_packets += 1
        self.is_waiting = False
        return