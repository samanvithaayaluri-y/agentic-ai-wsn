import random, time, json

NODES = 20
OUT = "wsn_raw_log.json"

def generate_packet():
    # 1. Base packet structure (Normal)
    packet = {
        "source": f"Node{random.randint(1, NODES)}",
        "destination": f"Node{random.randint(1, NODES)}",
        "packet_size": random.randint(20, 120),
        "hop_count": random.randint(1, 6),
        "delay": round(random.uniform(1.0, 30.0), 2),
        "rssi": random.randint(-90, -40),
        "timestamp": time.time(),
        "dropped": False,
        "attack": "normal"
    }

    # 2. CYCLE LOGIC: Rotates attack type every 30 seconds
    # 0 = Normal, 1 = Flooding, 2 = Blackhole, 3 = Zero-Day
    cycle = (int(time.time()) // 30) % 4 

    if cycle == 1:
        packet["attack"] = "flooding"
        packet["packet_size"] = random.randint(30000, 50000)
    elif cycle == 2:
        packet["attack"] = "blackhole"
        packet["dropped"] = True
        packet["packet_size"] = 2
        packet["hop_count"] = 12
    elif cycle == 3:
        packet["attack"] = "unknown_exploit"
        packet["packet_size"] = random.randint(80, 150)
        packet["hop_count"] = 40
        packet["rssi"] = 10  # This triggers the Isolation Forest outlier check
    
    return packet

if __name__ == "__main__":
    print("🚀 Simulator started: Rotating Attack Cycle Enabled (30s intervals).")
    
    # Use 'w' to clear previous logs on start
    open(OUT, "w").close() 
    
    while True:
        p = generate_packet()
        with open(OUT, "a") as f:
            f.write(json.dumps(p) + "\n")
        
        # Adaptive sleep to maintain realism
        if p["attack"] == "flooding":
            time.sleep(0.02)
        elif p["attack"] == "blackhole" or p["attack"] == "unknown_exploit":
            time.sleep(0.05)
        else:
            time.sleep(0.2)









# import random, time, json

# NODES = 20
# OUT = "wsn_raw_log.json"

# def generate_packet():
#     packet = {
#         "source": f"Node{random.randint(1, NODES)}",
#         "destination": f"Node{random.randint(1, NODES)}",
#         "packet_size": random.randint(20, 120),
#         "hop_count": random.randint(1, 6),
#         "delay": round(random.uniform(1.0, 30.0), 2),
#         "rssi": random.randint(-90, -40),
#         "timestamp": time.time(),
#         "dropped": False,
#         "attack": "normal"
#     }

#     r = random.random()

#     if r < 0.15:
#         packet["attack"] = "sinkhole"
#         packet["hop_count"] = random.randint(6, 12)
#         packet["rssi"] = random.randint(-60, -30)
#     elif r < 0.30: 
#         packet["attack"] = "blackhole"
#         packet["dropped"] = True
#         packet["packet_size"] = 2
#         packet["hop_count"] = 12
#     elif r < 0.45:
#         packet["attack"] = "grayhole"
#         packet["dropped"] = random.random() < 0.4  
#     elif r < 0.60:
#         packet["attack"] = "sybil"
#         packet["source"] = packet["source"] + f"_alias{random.randint(1,5)}"
#     elif r < 0.75:
#         packet["attack"] = "wormhole"
#         packet["delay"] = round(random.uniform(0.1, 2.0), 2)
#         packet["hop_count"] = random.randint(1, 2)
#     elif r < 0.90:
#         packet["attack"] = "flooding"
#         packet["packet_size"] = random.randint(30000,50000)
    
#     return packet

# if __name__ == "__main__":
#     print("🚀 Simulator started: High-intensity attacks enabled.")
#     open(OUT, "w").close() # Use 'w' to clear previous logs on start
#     while True:
#         p = generate_packet()
#         with open(OUT, "a") as f:
#             f.write(json.dumps(p) + "\n")
#         # Change the last line to:
#         time.sleep(0.02 if p["attack"] == "flooding" else 0.05 if p["attack"] == "blackhole" else 0.2)






















# import random, time, json

# NODES = 20
# OUT = "wsn_raw_log.json"

# def generate_packet():
#     # -----------------------------
#     # Normal packet behavior
#     # -----------------------------
#     packet = {
#         "source": f"Node{random.randint(1, NODES)}",
#         "destination": f"Node{random.randint(1, NODES)}",
#         "packet_size": random.randint(20, 120),
#         "hop_count": random.randint(1, 6),
#         "delay": round(random.uniform(1.0, 30.0), 2),
#         "rssi": random.randint(-90, -40),
#         "timestamp": time.time(),
#         "dropped": False,
#         "attack": "normal"
#     }

#     # -----------------------------
#     # Attack injection - Fixed Logic
#     # -----------------------------
#     r = random.random()

#     # Give each attack a unique, non-overlapping range
#     if r < 0.15:
#         packet["attack"] = "sinkhole"
#         packet["hop_count"] = random.randint(6, 12)
#         packet["rssi"] = random.randint(-60, -30)

#     elif r < 0.30: # Corrected threshold to prevent swallowing other attacks
#         packet["attack"] = "blackhole"
#         packet["dropped"] = True

#     elif r < 0.45:
#         packet["attack"] = "grayhole"
#         packet["dropped"] = random.random() < 0.4  

#     elif r < 0.60:
#         packet["attack"] = "sybil"
#         packet["source"] = packet["source"] + f"_alias{random.randint(1,5)}"

#     elif r < 0.75:
#         packet["attack"] = "wormhole"
#         packet["delay"] = round(random.uniform(0.1, 2.0), 2)
#         packet["hop_count"] = random.randint(1, 2)

#     elif r < 0.90:
#         packet["attack"] = "flooding"
#         packet["packet_size"] = random.randint(200, 600)
    
#     # Else remains 'normal' as initialized above

#     return packet

# if __name__ == "__main__":
#     print("Starting realistic WSN simulator with balanced attack logic...")
#     open(OUT, "a").close()

#     while True:
#         p = generate_packet()
#         with open(OUT, "a") as f:
#             f.write(json.dumps(p) + "\n")

#         if p["attack"] == "flooding":
#             time.sleep(0.05)   # high-rate burst
#         else:
#             time.sleep(0.2)    # normal traffic