import time
import random

class HumanMind:
    def __init__(self, name, memories):
        self.name = name
        self.memories = memories  # List of strings/data
        self.is_biological = True

    def __str__(self):
        status = "Biological" if self.is_biological else "Digital"
        return f"Subject: {self.name} | Status: {status} | Integrity: {len(self.memories)} engrams"

class UploadSimulator:
    def __init__(self):
        self.cloud_server = []

    def start_upload(self, human):
        print(f"--- Initializing Upload for {human.name} ---")
        uploaded_data = []
        
        for i, memory in enumerate(human.memories):
            # Simulate neural scanning delay
            time.sleep(0.5) 
            integrity = random.uniform(0.95, 1.0) # Simulate data loss risk
            
            print(f"Processing Engram {i+1}/{len(human.memories)}: '{memory}'... ({integrity:.2%} integrity)")
            uploaded_data.append({"data": memory, "integrity": integrity})
        
        # Transitioning the state
        human.is_biological = False
        self.cloud_server.append(uploaded_data)
        
        print("\n--- Upload Complete ---")
        print(f"Mind state of {human.name} is now hosted on the Digital Substrate.")

# --- Running the Simulation ---

# Defining a profile (incorporating your interests)
richard_mind = HumanMind(
    name="Richard",
    memories=[
        "Memory of walking in nature with daughter",
        "Business strategy for sustainable tech",
        "Spiritual realization of interconnectedness",
        "Favorite vegan recipe: Lentil Dahl"
    ]
)

sim = UploadSimulator()
print(sim.start_upload(richard_mind))
print(richard_mind)
