from tools import web_search, calculate


# Test the calculator
print("\n--- CALCULATOR TEST ---")

answer = calculate("25 * 4 + 10")
print("Calculation result:", answer)


# Test web search
print("\n--- WEB SEARCH TEST ---")

results = web_search("Benefits of artificial intelligence in healthcare")

if isinstance(results, dict) and "error" in results:
    print(results["error"])
else:
    for number, result in enumerate(results, start=1):
        print(f"\nResult {number}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Description:", result["snippet"])