from duckduckgo_search import DDGS
try:
    results = DDGS().text("what is the time right now in India", max_results=1)
    if results:
        print("RESULT:", results[0]['body'])
    else:
        print("No results")
except Exception as e:
    print("Error:", e)
