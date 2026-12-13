import os

entry = """Introducing PlantPal Pro: a Kubernetes cluster that waters one houseplant, with canary deployments, audit logs, and a 40-page incident runbook."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
