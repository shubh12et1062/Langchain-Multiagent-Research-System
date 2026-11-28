from src.tools.tools import web_search, scrape_url


results = web_search.invoke("Latest News on AI")
print(results)



#page_text = scrape_url("https://docs.python.org/3/tutorial/introduction.html")
#print(page_text[:500])
