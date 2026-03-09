import requests
from textblob import TextBlob
import re
from urllib.parse import quote
import pyttsx3
import time

# ==============================
# API KEY
# ==============================
GNEWS_API_KEY = "30d98aec0df6404bbaa39cdbc97b72dc"

# ==============================
# NEWS TOPICS
# ==============================
TOPICS = [
    "Artificial Intelligence",
    "Technology",
    "Business",
    "World Politics",
    "Sports"
]

# ==============================
# TEXT-TO-SPEECH SETUP
# ==============================
engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

# ==============================
# FETCH NEWS
# ==============================
def fetch_news(topic):
    try:
        encoded_topic = quote(topic)
        url = f"https://gnews.io/api/v4/search?q={encoded_topic}&lang=en&max=10&apikey={GNEWS_API_KEY}"
        response = requests.get(url, timeout=30)
        if response.status_code != 200:
            print(f"Error fetching news for topic '{topic}': HTTP {response.status_code}")
            return []
        data = response.json()
        articles = []
        for article in data.get("articles", []):
            title = article.get("title", "")
            description = article.get("description") or ""
            text = f"{title}. {description}".strip()
            if text and text != ". ":
                articles.append(text)
        return articles
    except:
        return []

# ==============================
# GENERATE DIGEST
# ==============================
def generate_digest(articles):
    combined_text = " ".join(articles)
    sentences = re.split(r'(?<=[.!?])\s+', combined_text)
    sentences = [s.strip() for s in sentences if s.strip()]
    digest_sentences = sentences[:500]
    return digest_sentences

# ==============================
# SENTIMENT ANALYSIS
# ==============================
def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# ==============================
# MAIN FUNCTION
# ==============================
def news_digest_agent():
    print("📰 Welcome to AI News Digest Agent")
    print("Available topics:")
    for i, topic in enumerate(TOPICS, 1):
        print(f"{i}. {topic}")
    
    # Ask user which topic to read
    choice = input("Enter the number of the topic you want to read: ")
    try:
        choice = int(choice)
        if choice < 1 or choice > len(TOPICS):
            print("Invalid choice. Exiting.")
            return
    except:
        print("Invalid input. Exiting.")
        return
    
    topic = TOPICS[choice - 1]
    speak(f"Fetching news for {topic}...")
    articles = fetch_news(topic)
    if not articles:
        speak(f"No articles found for {topic}.")
        return
    
    digest_sentences = generate_digest(articles)
    digest_text = " ".join(digest_sentences)
    sentiment_result = analyze_sentiment(digest_text)
    
    print(f"\n===== {topic} News Digest =====")
    print(digest_text)
    print(f"\nSentiment: {sentiment_result}")
    
    # Ask if user wants it read aloud
    read_choice = input("Do you want me to read this news aloud? (yes/no): ").strip().lower()
    if read_choice in ["yes", "y"]:
        speak(f"Topic: {topic}. This news is mostly {sentiment_result}.")
        for sentence in digest_sentences:
            speak(sentence)
            time.sleep(0.05)
    
    speak("Digest complete!")

# ==============================
# CALL FUNCTION DIRECTLY
# ==============================
news_digest_agent()