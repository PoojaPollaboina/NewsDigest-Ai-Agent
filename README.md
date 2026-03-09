# News Sentiment Agent

A Python-based AI news digest agent that fetches news articles from various topics, generates a concise digest, performs sentiment analysis on the content, and can read the news aloud using text-to-speech.

## Features

- **News Fetching**: Retrieves latest news articles from GNews API for predefined topics
- **Digest Generation**: Creates a concise digest from multiple news articles
- **Sentiment Analysis**: Analyzes the overall sentiment (Positive/Negative/Neutral) of the news using TextBlob
- **Text-to-Speech**: Reads the news digest aloud using pyttsx3

## Prerequisites

Before running this script, ensure you have the following Python packages installed:

```bash
pip install requests textblob pyttsx3
```

You may also need to initialize TextBlob corpora:

```bash
python -m textblob.download_corpora
```

## Configuration

### API Key

The script uses the GNews API for fetching news articles. The API key is configured in the code:

```python
GNEWS_API_KEY = "30d98aec0df6404bbaa39cdbc97b72dc"
```

> **Note**: It's recommended to use your own API key. You can get a free API key from [GNews.io](https://gnews.io/).

### News Topics

The script fetches news for the following predefined topics:

- Artificial Intelligence
- Technology
- Business
- World Politics
- Sports

You can modify the `TOPICS` list in the code to add or remove topics.

## Usage

1. Run the script:

```bash
python news_sentiment_agent.py
```

2. The script will display a list of available topics with their numbers.

3. Enter the number of the topic you want to read (e.g., `1` for Artificial Intelligence).

4. The script will fetch the latest news, generate a digest, and analyze the sentiment.

5. After displaying the digest, you'll be asked: "Do you want me to read this news aloud?"

   - Type `yes` or `y` to have the news read aloud
   - Type `no` or `n` to skip

## Functions Overview

| Function | Description |
|----------|-------------|
| `speak(text)` | Initializes text-to-speech engine and speaks the given text |
| `fetch_news(topic)` | Fetches news articles for a given topic from GNews API |
| `generate_digest(articles)` | Combines article titles and descriptions into a digest |
| `analyze_sentiment(text)` | Analyzes the sentiment of the text using TextBlob |
| `news_digest_agent()` | Main function that orchestrates the entire news digest process |

## Dependencies

- **requests**: For making HTTP requests to the GNews API
- **textblob**: For natural language processing and sentiment analysis
- **pyttsx3**: For text-to-speech conversion
- **re**: For text processing (built-in)
- **urllib**: For URL encoding (built-in)
- **time**: For adding delays (built-in)

## Example Output

```
📰 Welcome to AI News Digest Agent
Available topics:
1. Artificial Intelligence
2. Technology
3. Business
4. World Politics
5. Sports
Enter the number of the topic you want to read: 1
Fetching news for Artificial Intelligence...

===== Artificial Intelligence News Digest =====
[News article content...]
Sentiment: Positive
Do you want me to read this news aloud? (yes/no): yes
```

## License

This project is for educational and personal use.
