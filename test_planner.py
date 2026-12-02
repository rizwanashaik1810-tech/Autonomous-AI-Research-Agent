from planner import create_plan

goal = "Research the benefits and risks of artificial intelligence in healthcare."

plan = create_plan(goal)

print("\nRESEARCH PLAN")
print("Goal:", plan["goal"])

for number, step in enumerate(plan["steps"], start=1):
    print(f"{number}. {step}")