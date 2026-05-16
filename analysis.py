import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob

print("--- STARTING DATA ANALYSIS ---")

# 1. Read the scraped data file safely
try:
    df = pd.read_csv('live_app_reviews.csv')
    print(f"Successfully loaded {len(df)} raw reviews.")
except FileNotFoundError:
    print("Error: 'live_app_reviews.csv' not found. Run scraper.py first!")
    exit()

# 2. Data Cleaning: Drop rows with missing text values
df = df.dropna(subset=['content'])

# 3. Handle Multilingual Sentiment (Translate Hindi to English for TextBlob scoring)
def get_hindi_sentiment(text):
    try:
        blob = TextBlob(str(text))
        # Check if the text is in Hindi/non-English, then translate it to English
        if blob.detect_language() != 'en':
            translated_blob = blob.translate(to='en')
            return translated_blob.sentiment.polarity
        return blob.sentiment.polarity
    except Exception:
        # If translation limits hit or fails, fallback to scoring directly
        return TextBlob(str(text)).sentiment.polarity

print("Processing translation and sentiment metrics (this might take a minute)...")
df['sentiment_score'] = df['content'].apply(get_hindi_sentiment)

# 4. Filter for Common Technical Problems (The "Gripes" Filter)
# Looking for typical terms matching poor app performance or update issues
low_ratings = df[df['score'] <= 2]
tech_issues = low_ratings[low_ratings['content'].str.contains('bug|crash|slow|error|update|chal nahi raha', case=False, na=False)]

print("\n--- SAMPLE USER COMPLAINTS FOUND ---")
if not tech_issues.empty:
    print(tech_issues['content'].head(3).values)
else:
    print(df['content'].head(3).values)

# 5. Generate and Save Data Visualization Boxplot
plt.figure(figsize=(9, 5))
sns.boxplot(x='score', y='sentiment_score', data=df, palette='Set2', hue='score', legend=False)
plt.title('User Sentiment Profile vs. App Star Rating (Hindi Dataset)')
plt.xlabel('Star Rating Assigned by User (1 to 5)')
plt.ylabel('Calculated Sentiment Polarity Score (-1 to 1)')

# Save final graphical plot asset
plt.savefig('sentiment_analysis_output.png')
print("\nSuccess! Visualization chart saved as 'sentiment_analysis_output.png'.")