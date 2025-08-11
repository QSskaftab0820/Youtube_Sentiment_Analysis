# # # #pip install google-api-python-client pandas nltk textblob matplotlib
# # # # Fetch YouTube Comments with API
# # # from googleapiclient.discovery import build
# # # import pandas as pd

# # # api_key = 'AIzaSyBb2RjzQ_RRAQqKBeGDGG99sBZ1OgpEU9I'
# # # video_id = '7zcsU1-OLxA'
# # #   # from the URL
# # # #comments = get_comments(video_id)


# # # youtube = build('youtube', 'v3', developerKey=api_key)

# # # def get_comments(video_id):
# # #     comments = []
# # #     response = youtube.commentThreads().list(
# # #         part='snippet',
# # #         videoId=video_id,
# # #         maxResults=100,
# # #         textFormat='plainText'
# # #     ).execute()

# # #     for item in response['items']:
# # #         comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
# # #         comments.append(comment)

# # #     return comments

# # # comments = get_comments('dQw4w9WgXcQ')  # example video
# # # df = pd.DataFrame(comments, columns=["Comment"])

# # # # Clean Text & Do Sentiment Analysis
# # # from textblob import TextBlob

# # # def analyze_sentiment(comment):
# # #     analysis = TextBlob(comment)
# # #     polarity = analysis.sentiment.polarity
# # #     if polarity > 0:
# # #         return "Positive"
# # #     elif polarity == 0:
# # #         return "Neutral"
# # #     else:
# # #         return "Negative"

# # # df["Sentiment"] = df["Comment"].apply(analyze_sentiment)

# # # #Show Results
# # # import matplotlib.pyplot as plt

# # # df["Sentiment"].value_counts().plot(kind='bar', color=['green', 'red', 'gray'])
# # # plt.title("YouTube Comment Sentiment Analysis")
# # # plt.xlabel("Sentiment")
# # # plt.ylabel("Count")
# # # plt.show()

# # # streamlit run youtube_sentiment_app.py

# # import streamlit as st
# # import pandas as pd
# # import re
# # from textblob import TextBlob
# # import matplotlib.pyplot as plt
# # from googleapiclient.discovery import build

# # # Set your API key here
# # api_key = 'AIzaSyBb2RjzQ_RRAQqKBeGDGG99sBZ1OgpEU9I'

# # # Streamlit UI
# # st.title("📺 YouTube Comment Sentiment Analysis")

# # video_url = st.text_input("Enter YouTube Video URL")

# # # Extract video ID from full URL
# # def extract_video_id(url):
# #     video_id = None
# #     pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
# #     match = re.search(pattern, url)
# #     if match:
# #         video_id = match.group(1)
# #     return video_id

# # # Get comments from YouTube API
# # def get_comments(video_id):
# #     youtube = build('youtube', 'v3', developerKey=api_key)
# #     comments = []
# #     next_page_token = None

# #     while True:
# #         response = youtube.commentThreads().list(
# #             part='snippet',
# #             videoId=video_id,
# #             maxResults=100,
# #             pageToken=next_page_token,
# #             textFormat='plainText'
# #         ).execute()

# #         for item in response['items']:
# #             comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
# #             comments.append(comment)

# #         next_page_token = response.get('nextPageToken')
# #         if not next_page_token:
# #             break

# #     return comments

# # # Analyze sentiment
# # def analyze_sentiment(comment):
# #     analysis = TextBlob(comment)
# #     polarity = analysis.sentiment.polarity
# #     if polarity > 0:
# #         return "Positive"
# #     elif polarity == 0:
# #         return "Neutral"
# #     else:
# #         return "Negative"

# # if video_url:
# #     with st.spinner("Analyzing comments..."):
# #         video_id = extract_video_id(video_url)
# #         if not video_id:
# #             st.error("Invalid YouTube URL. Please enter a valid one.")
# #         else:
# #             comments = get_comments(video_id)
# #             if not comments:
# #                 st.warning("No comments found.")
# #             else:
# #                 df = pd.DataFrame(comments, columns=["Comment"])
# #                 df["Sentiment"] = df["Comment"].apply(analyze_sentiment)

# #                 st.subheader("📊 Sentiment Distribution")
# #                 sentiment_counts = df["Sentiment"].value_counts()
# #                 st.bar_chart(sentiment_counts)

# #                 st.subheader("📝 Comments with Sentiment")
# #                 st.dataframe(df)


# # streamlit run youtube_sentiment_dashboard.py

# import streamlit as st
# import pandas as pd
# import re
# from textblob import TextBlob
# import matplotlib.pyplot as plt
# from googleapiclient.discovery import build
# from io import BytesIO

# # ---------- SETTINGS ----------
# st.set_page_config(page_title="YouTube Sentiment Dashboard", layout="wide")
# api_key = 'AIzaSyBb2RjzQ_RRAQqKBeGDGG99sBZ1OgpEU9I'

# st.title("🎥 YouTube Comment Sentiment Dashboard")

# # ---------- UTILITY FUNCTIONS ----------

# def extract_video_id(url):
#     pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
#     match = re.search(pattern, url)
#     return match.group(1) if match else None

# def get_comments(video_id):
#     youtube = build('youtube', 'v3', developerKey=api_key)
#     comments = []
#     next_page_token = None
#     while True:
#         response = youtube.commentThreads().list(
#             part='snippet',
#             videoId=video_id,
#             maxResults=100,
#             pageToken=next_page_token,
#             textFormat='plainText'
#         ).execute()

#         for item in response['items']:
#             comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
#             comments.append(comment)

#         next_page_token = response.get('nextPageToken')
#         if not next_page_token:
#             break
#     return comments

# def analyze_sentiment(comment):
#     analysis = TextBlob(comment)
#     polarity = analysis.sentiment.polarity
#     if polarity > 0:
#         return "Positive"
#     elif polarity == 0:
#         return "Neutral"
#     else:
#         return "Negative"

# def convert_df_to_csv(df):
#     return df.to_csv(index=False).encode('utf-8')

# # ---------- MAIN SECTION ----------

# with st.sidebar:
#     st.header("🔗 Enter YouTube Video URL")
#     video_url = st.text_input("Paste the YouTube link here")

#     if video_url:
#         video_id = extract_video_id(video_url)
#         if not video_id:
#             st.error("Invalid YouTube URL. Please enter a valid one.")
#         else:
#             with st.spinner("🔍 Fetching comments and analyzing sentiment..."):
#                 comments = get_comments(video_id)
#                 if not comments:
#                     st.warning("No comments found.")
#                     st.stop()

#                 df = pd.DataFrame(comments, columns=["Comment"])
#                 df["Sentiment"] = df["Comment"].apply(analyze_sentiment)

#                 sentiment_counts = df["Sentiment"].value_counts()

#                 st.success("✅ Analysis Complete!")

#                 csv_data = convert_df_to_csv(df)
#                 st.download_button(
#                     label="📥 Download CSV",
#                     data=csv_data,
#                     file_name="youtube_sentiment_analysis.csv",
#                     mime='text/csv'
#                 )

# # ---------- DASHBOARD DISPLAY ----------

# if video_url and 'df' in locals():

#     col1, col2 = st.columns(2)
#     with col1:
#         st.subheader("📊 Sentiment Distribution (Bar)")
#         st.bar_chart(df["Sentiment"].value_counts())

#     with col2:
#         st.subheader("🎯 Sentiment Proportion (Pie)")
#         fig, ax = plt.subplots()
#         df["Sentiment"].value_counts().plot.pie(autopct="%1.1f%%", colors=["green", "gray", "red"], ax=ax)
#         ax.set_ylabel("")
#         ax.set_title("Sentiment Breakdown")
#         st.pyplot(fig)

#     st.markdown("---")
#     st.subheader("📋 Sample Comments with Sentiment")
#     st.dataframe(df.head(50), use_container_width=True)

# streamlit run youtube_nltk_wordcloud_app.py
import streamlit as st
import pandas as pd
import re
from textblob import TextBlob
from googleapiclient.discovery import build
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords
import string
from collections import Counter
import plotly.express as px

# Ensure NLTK data is downloaded
nltk.download('punkt')
nltk.download('stopwords')

# Page Config
st.set_page_config(page_title="YouTube Comment Analyzer", layout="wide")
st.title("📊 YouTube Comment Analyzer using NLTK + WordCloud")

# API Key (replace with your own for production)
api_key = 'AIzaSyBb2RjzQ_RRAQqKBeGDGG99sBZ1OgpEU9I'  # 🔐 Replace with your valid YouTube Data API key

# Extract video ID
def extract_video_id(url):
    pattern = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(pattern, url)
    return match.group(1) if match else None

# Get comments from video
def get_comments(video_id):
    youtube = build('youtube', 'v3', developerKey=api_key)
    comments = []
    next_page_token = None
    while True:
        response = youtube.commentThreads().list(
            part='snippet',
            videoId=video_id,
            maxResults=100,
            pageToken=next_page_token,
            textFormat='plainText'
        ).execute()
        for item in response['items']:
            comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
            comments.append(comment)
        next_page_token = response.get('nextPageToken')
        if not next_page_token:
            break
    return comments

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = nltk.word_tokenize(text)
    stop_words = set(stopwords.words("english") + list(STOPWORDS))
    filtered = [word for word in tokens if word not in stop_words and word.isalpha()]
    return " ".join(filtered)

# Sentiment analysis
def analyze_sentiment(comment):
    analysis = TextBlob(comment).sentiment
    polarity = analysis.polarity
    if polarity > 0:
        sentiment = "Positive"
    elif polarity == 0:
        sentiment = "Neutral"
    else:
        sentiment = "Negative"
    return sentiment, polarity

# Sidebar input
with st.sidebar:
    st.header("🔗 Enter YouTube Video URL")
    video_url = st.text_input("Paste a full YouTube video link here")
    keyword_filter = st.text_input("🔍 Filter comments by keyword (optional)")

# Main logic
if video_url:
    video_id = extract_video_id(video_url)
    if not video_id:
        st.error("❌ Invalid YouTube URL.")
    else:
        with st.spinner("⏳ Fetching and analyzing comments..."):
            comments = get_comments(video_id)
            if not comments:
                st.warning("⚠️ No comments found.")
                st.stop()

            df = pd.DataFrame(comments, columns=["Comment"])
            df["Cleaned"] = df["Comment"].apply(clean_text)
            df[["Sentiment", "Polarity"]] = df["Comment"].apply(lambda x: pd.Series(analyze_sentiment(x)))

        st.success("✅ Analysis Complete!")

        # Filtered view
        if keyword_filter:
            df = df[df["Comment"].str.contains(keyword_filter, case=False, na=False)]
            st.info(f"🔍 Showing comments containing: `{keyword_filter}`")

        # Layout
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("☁️ WordCloud of Comments")
            all_text = " ".join(df["Cleaned"])
            wc = WordCloud(width=800, height=400, background_color='black', colormap='Set2').generate(all_text)
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.imshow(wc, interpolation='bilinear')
            ax.axis('off')
            st.pyplot(fig)

        with col2:
            st.subheader("📊 Sentiment Distribution")
            sentiment_counts = df["Sentiment"].value_counts().reset_index()
            sentiment_counts.columns = ["Sentiment", "Count"]

            fig_pie = px.pie(sentiment_counts, values="Count", names="Sentiment", hole=0.4)
            st.plotly_chart(fig_pie, use_container_width=True)

            st.subheader("🧠 Most Common Words")
            word_freq = Counter(" ".join(df["Cleaned"]).split()).most_common(10)
            word_df = pd.DataFrame(word_freq, columns=["Word", "Frequency"])
            st.dataframe(word_df)

        # Emoji summary
        st.markdown("### 😃 Sentiment Summary")
        st.markdown(f"- 👍 **Positive**: {df[df['Sentiment']=='Positive'].shape[0]}")
        st.markdown(f"- 😐 **Neutral**: {df[df['Sentiment']=='Neutral'].shape[0]}")
        st.markdown(f"- 👎 **Negative**: {df[df['Sentiment']=='Negative'].shape[0]}")

        # Data Preview
        st.markdown("---")
        st.subheader("📋 Sample Comments")
        st.dataframe(df.head(50), use_container_width=True)

        # Download
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download CSV", csv, "youtube_comments_analysis.csv", "text/csv")
