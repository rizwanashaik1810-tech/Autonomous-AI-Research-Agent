from error_handler import execute_with_recovery

print("\n--- SELF-CORRECTION TEST ---")

result = execute_with_recovery(
    step="Calculate 25 divided by zero",
    tool_name="calculator",
    tool_input="25 / 0"
)

print("\nFINAL TEST RESULT:")
print(result)