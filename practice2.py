# 1. Read the bug details
project_name = input("Project name: ")
bug_id = input("Bug ID: ")
description = input("Bug description: ")

severity = int(input("Severity (1–5): "))
fixing_hours = float(input("Estimated fixing hours: "))
hourly_rate = float(input("Developer's hourly rate: "))

reproducible_answer = input("Is the bug reproducible (yes/no)? ")
is_reproducible = reproducible_answer == "yes"

# 2. Calculate the time and cost
fixing_cost = fixing_hours * hourly_rate
testing_hours = fixing_hours * 0.25
total_hours = fixing_hours + testing_hours
total_cost = total_hours * hourly_rate

# 3. Check the conditions
is_critical = severity >= 4
takes_more_than_8_hours = fixing_hours > 8
is_over_budget = total_cost > 1000
is_urgent = is_critical and is_reproducible

# 4. Print the report
print(f"\n--- Bug Report ---")
print(f"Project: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Description: {description}")
print(f"Severity: {severity}/5")
print(f"Reproducible: {is_reproducible}")
print(f"Fixing time: {fixing_hours:.2f} hours")
print(f"Fixing cost: \${fixing_cost:,.2f}")
print(f"Testing time: {testing_hours:.2f} hours")
print(f"Total time: {total_hours:.2f} hours")
print(f"Total estimated cost: \${total_cost:,.2f}")
print(f"Critical: {is_critical}")
print(f"Fixing takes more than 8 hours: {takes_more_than_8_hours}")
print(f"Total cost exceeds $1,000: {is_over_budget}")
print(f"Requires urgent attention: {is_urgent}")