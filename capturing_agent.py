# capturing_agent.py
import time, json, os

SRC = "/home/samanvitha/ns-allinone-3.39/ns-3.39/wsn_raw_log_v2.json"
OUT = "captured_packets.json"

def tail_file(infile):
    with open(infile, "r") as f:
        f.seek(0, 2)  # go to end
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.1)
                continue
            yield line

if __name__ == "__main__":
    print("Capturing Agent started...")
    # ensure output exists
    open(OUT, "a").close()
    for line in tail_file(SRC):
        try:
            packet = json.loads(line.strip())
        except Exception:
            continue
     
        with open(OUT, "a") as f:
            f.write(json.dumps(packet) + "\n")
