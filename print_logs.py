import json

try:
    with open('jobs/2026-07-21__15-32-16/result.json') as f:
        data = json.load(f)
    
    # Handle different Harbor result formats
    trial = data[0] if isinstance(data, list) else data.get("trials", [{}])[0]

    print("\n--- 🚨 AGENT ERROR ---")
    print(trial.get("agent", {}).get("stderr", "None"))
    
    print("\n--- 🧪 VERIFIER STDOUT ---")
    print(trial.get("verifier", {}).get("stdout", "None"))
    
    print("\n--- 🧪 VERIFIER STDERR ---")
    print(trial.get("verifier", {}).get("stderr", "None"))
except Exception as e:
    print(f"Error parsing log: {e}")
