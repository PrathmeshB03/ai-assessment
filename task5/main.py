import json

# Tools
def calculate_downtime(hours, cost_per_hour):
    return hours * cost_per_hour

def estimate_repair_cost(parts_cost, labor_cost):
    return parts_cost + labor_cost

def generate_summary(report_text):
    return report_text[:50]

# Simulated LLM decision (mock)
query = "Calculate downtime for 5 hours at 100 per hour"

# Fake model decision logic
if "downtime" in query.lower():
    tool_name = "calculate_downtime"
    args = {"hours": 5, "cost_per_hour": 100}
elif "repair" in query.lower():
    tool_name = "estimate_repair_cost"
    args = {"parts_cost": 200, "labor_cost": 100}
else:
    tool_name = "generate_summary"
    args = {"report_text": query}

# Execute tool
if tool_name == "calculate_downtime":
    result = calculate_downtime(**args)
elif tool_name == "estimate_repair_cost":
    result = estimate_repair_cost(**args)
else:
    result = generate_summary(**args)

# Logs (IMPORTANT)
print("Model Decision:", tool_name)
print("Arguments:", args)
print("Final Result:", result)