import wikipedia
try:
    print(wikipedia.summary("time", sentences=2))
except Exception as e:
    print("Error:", type(e), e)
