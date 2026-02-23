# etl_youtube.py

import os
import requests
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime

# -----------------------------
# Configuration
# -----------------------------
API_KEY = os.getenv("YOUTUBE_API_KEY")
DB_NAME = "youtube_db"
DB_USER = "postgres"
DB_PASSWORD = "password"
DB_HOST = "localhost"
DB_PORT = "5432"

if not API_KEY:
    raise ValueError("YOUTUBE_API_KEY environment variable not set")

URL = (
    "https://www.googleapis.com/youtube/v3/videos"
    f"?part=snippet,statistics"
    f"&chart=mostPopular"
    f"&regionCode=US"
    f"&maxResults=10"
    f"&key={API_KEY}"
)

# -----------------------------
# Step 1: Extract
# -----------------------------
try:
    response = requests.get(URL)
    response.raise_for_status()
    data = response.json()
except Exception as e:
    raise Exception(f"API Request Failed: {e}")

videos = []
for item in data.get("items", []):
    videos.append({
        "video_id": item["id"],
        "title": item["snippet"]["title"],
        "channel": item["snippet"]["channelTitle"],
        "published": item["snippet"]["publishedAt"],
        "views": item["statistics"].get("viewCount", 0),
        "likes": item["statistics"].get("likeCount", 0),
    })

df = pd.DataFrame(videos)

if df.empty:
    print("No data retrieved from API.")
    exit()

# -----------------------------
# Step 2: Transform
# -----------------------------
df["views"] = pd.to_numeric(df["views"], errors="coerce").fillna(0).astype("int64")
df["likes"] = pd.to_numeric(df["likes"], errors="coerce").fillna(0).astype("int64")
df["published"] = pd.to_datetime(df["published"], errors="coerce")

df.drop_duplicates(subset=["video_id"], inplace=True)
df.dropna(subset=["video_id"], inplace=True)

# -----------------------------
# Step 3: Load
# -----------------------------
try:
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS youtube_trending (
            video_id TEXT PRIMARY KEY,
            title TEXT,
            channel TEXT,
            published TIMESTAMP,
            views BIGINT,
            likes BIGINT
        )
    """)

    # Prepare data for bulk insert
    records = df.to_records(index=False)
    values = [tuple(row) for row in records]

    insert_query = """
        INSERT INTO youtube_trending (video_id, title, channel, published, views, likes)
        VALUES %s
        ON CONFLICT (video_id) DO NOTHING
    """

    execute_values(cursor, insert_query, values)
    conn.commit()

except Exception as e:
    print("Database Error:", e)

finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()

print("YouTube ETL pipeline completed successfully.")
