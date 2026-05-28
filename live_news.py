from newsapi import NewsApiClient

# Replace with your API key
API_KEY = "e34b18db4b194a9f8ac033c402a0594f"

newsapi = NewsApiClient(api_key=API_KEY)

top_headlines = newsapi.get_top_headlines(
    language='en',
    country='us'
)

articles = top_headlines['articles']

print("\nLIVE NEWS HEADLINES:\n")

for i, article in enumerate(articles):
    print(f"{i+1}. {article['title']}")