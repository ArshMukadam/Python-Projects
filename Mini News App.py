import requests

API_KEY = "0bff24a527004d78994406b21ba4f1d5"
BASE_URL = "https://newsapi.org/v2/top-headlines"

topics = {
    "bollywood": "entertainment",
    "entertainment": "entertainment",
    "sports": "sports",
    "politics": "general",
    "technology": "technology",
    "business": "business",
    "health": "health"
}

def get_news(topic):
   
    params = {
        "q": topic,       
        "language": "en",
        "sortBy": "publishedAt",
        "apiKey": API_KEY
    }
    response = requests.get("https://newsapi.org/v2/everything", params=params)

    if response.status_code == 200:
        data = response.json()
        articles = data.get("articles", [])
        if not articles:
            print("\nNo news found for this category.")
            return
        print(f"\nTop Headlines for {topic.capitalize()}:")
        print("-" * 60)
        for i, article in enumerate(articles[:10], 1):
            print(f"{i}. {article['title']}")
            print(f"   Source: {article['source']['name']}")
            print(f"   {article['url']}\n")
    else:
        print("Error fetching news:", response.status_code)

def main():
    print("\n********NEWS APP********")
    print("\nPlease select the topic you want to explore: ")
    for i, t in enumerate(topics.keys(), 1):
        print(f"{i}. {t.capitalize()}")

    try:
        choice = int(input("\nEnter your choice number: "))
        topic = list(topics.keys())[choice - 1]
        get_news(topic)
    except (ValueError, IndexError):
        print("Invalid choice! Please select a valid option.")

if __name__ == "__main__":
    main()
