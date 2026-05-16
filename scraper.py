import pandas as pd
from google_play_scraper import Sort, reviews

# FIX: Use the exact, official Android package ID string for Spotify
app_id = 'com.spotify.music'

print("Connecting to Google Play Store (India)... Fetching Hindi reviews.")

try:
    # Attempt to extract 1000 reviews from the Indian market in Hindi
    scraped_data, _ = reviews(
        app_id,
        lang='hi',        # 'hi' for Hindi language reviews
        country='in',     # 'in' for India market
        sort=Sort.NEWEST, # Get the absolute freshest reviews
        count=1000        # Number of reviews to grab
    )

    # Check if we actually got any data back before working on it
    if not scraped_data:
        print("\n--- WARNING ---")
        print("No reviews were returned from the server. The response was empty.")
    else:
        # Convert the raw data into a structured Pandas DataFrame
        df = pd.DataFrame(scraped_data)

        # Filter columns to keep only the necessary data for analysis
        columns_to_keep = ['userName', 'score', 'content', 'at', 'appVersion', 'thumbsUpCount']
        df = df[columns_to_keep]

        # Save to a local CSV file
        df.to_csv('live_app_reviews.csv', index=False)
        print(f"Success! Saved {len(df)} Hindi reviews to 'live_app_reviews.csv'.")

except Exception as e:
    print("\n--- ERROR DURING SCRAPING ---")
    print(f"Something went wrong: {e}")