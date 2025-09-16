import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv("metadata.csv")
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Title and description
st.title("CORD-19 Data Explorer")
st.write("An interactive app to explore COVID-19 research publications (2000–2024).")

# Show sample of data
if st.checkbox("Show raw data"):
    st.write(df.head(20))

# Year range slider
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select Year Range", min_year, max_year, (2010, 2022))

# Filter data
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Publications by year
st.subheader("Publications by Year")
pubs_by_year = filtered_df['year'].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(8,5))
pubs_by_year.plot(kind='bar', ax=ax, color="skyblue")
ax.set_title("Number of Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Count of Papers")
st.pyplot(fig)

# Top Journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)

fig, ax = plt.subplots(figsize=(8,5))
top_journals.plot(kind='bar', ax=ax, color="lightgreen")
ax.set_title("Top 10 Journals")
ax.set_xlabel("Journal")
ax.set_ylabel("Count of Papers")
st.pyplot(fig)

# Word Cloud
st.subheader("Word Cloud of Paper Titles")
text = " ".join(filtered_df['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

fig, ax = plt.subplots(figsize=(10,6))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# Word Frequency
st.subheader("Most Frequent Words in Titles")

from collections import Counter
import re

# Prepare words from titles
titles = " ".join(filtered_df['title'].dropna().tolist()).lower()
words = re.findall(r'\b\w+\b', titles)
word_counts = Counter(words)

# Top 20 words
common_words = word_counts.most_common(20)
word_df = pd.DataFrame(common_words, columns=['Word', 'Count'])

# Plot
fig, ax = plt.subplots(figsize=(10,6))
ax.bar(word_df['Word'], word_df['Count'], color="orange")
ax.set_title("Top 20 Most Frequent Words in Titles")
ax.set_xlabel("Word")
ax.set_ylabel("Frequency")
plt.xticks(rotation=45)
st.pyplot(fig)
