# Live App Review Sentiment Tracker (India Market)

A Python-based data pipeline that scrapes live user reviews for Spotify from the Google Play Store (targeting the Indian market) and analyzes user sentiment trends.

## Features
- **Live Data Scraping:** Uses `google-play-scraper` to fetch the latest 1,000 Hindi language reviews.
- **Sentiment Analysis:** Utilizes `TextBlob` to calculate sentiment polarity scores.
- **Data Visualization:** Generates a Seaborn boxplot comparing user star ratings against text sentiment scores.

## How to Run
1. Install dependencies: `pip install pandas google-play-scraper textblob matplotlib seaborn`
2. Run the scraper: `python scraper.py`
3. Run the analysis: `python analysis.py`

## Output
The analysis generates `sentiment_analysis_output.png` showing the distribution of user sentiments across different star ratings.