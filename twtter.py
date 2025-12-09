import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Sample data (fake tweets)
# -----------------------------
tweets = [
    "I love Python programming!",
    "Debugging is so frustrating...",
    "Python makes data analysis easy.",
    "I'm neutral about programming today.",
    "Machine learning is amazing!",
    "I hate syntax errors!",
    "Python tutorials are very helpful.",
    "This code is not working as expected.",
    "Data science is fascinating.",
    "I feel indifferent about coding today."
]

# -----------------------------
# Step 2: Sentiment Analysis
# -----------------------------
data = []
for t in tweets:
    polarity = TextBlob(t).sentiment.polarity
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    data.append([t, sentiment])

# Create DataFrame
df = pd.DataFrame(data, columns=['Tweet', 'Sentiment'])

# Save to CSV
df.to_csv("sample_sentiment.csv", index=False)
print("✅ Sentiment CSV saved as sample_sentiment.csv")
print(df)

# -----------------------------
# Step 3: Visualizations
# -----------------------------
# Pie chart for sentiment distribution
plt.figure(figsize=(6,6))
df['Sentiment'].value_counts().plot(
    kind='pie', 
    autopct='%1.1f%%', 
    startangle=90, 
    colors=['green','red','grey']
)
plt.title("Sentiment Distribution")
plt.ylabel("")  # hide y-label
plt.show()

# Bar chart for sentiment counts
plt.figure(figsize=(6,4))
df['Sentiment'].value_counts().plot(kind='bar', color=['green','red','grey'])
plt.title("Sentiment Counts")
plt.xlabel("Sentiment")
plt.ylabel("Number of Tweets")
plt.show()