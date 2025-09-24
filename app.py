import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from collections import Counter
import re
from wordcloud import WordCloud

# ===== Part 1: Load metadata =====
# Read the CSV with tab-separated values
df = pd.read_csv("cleaned_metadata.csv", sep='\t')

# Strip spaces from column names
df.columns = df.columns.str.strip()

# Convert publish_time to datetime and extract year
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Drop rows with missing title or publish_time
df = df.dropna(subset=['title', 'publish_time'])

# Add abstract word count
df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(x.split()))

# ===== Part 2: Streamlit App Layout =====
st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset.")

# Show sample data
st.subheader("Sample Data")
st.dataframe(df.head())

# ===== Part 3: Publications by Year =====
year_counts = df['year'].value_counts().sort_index()
st.subheader("Publications by Year")
fig, ax = plt.subplots()
year_counts.plot(kind='bar', ax=ax)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
st.pyplot(fig)

# ===== Part 4: Top Journals =====
top_journals = df['journal'].value_counts().head(10)
st.subheader("Top 10 Journals")
fig, ax = plt.subplots()
top_journals.plot(kind='barh', ax=ax)
plt.title('Top Journals')
st.pyplot(fig)

# ===== Part 5: Word Frequency in Titles =====
titles = ' '.join(df['title'].dropna()).lower()
words = re.findall(r'\w+', titles)
word_freq = Counter(words)

st.subheader("Most Frequent Words in Titles")
st.write(word_freq.most_common(20))

# ===== Part 6: Word Cloud =====
st.subheader("Word Cloud of Titles")
wc = WordCloud(width=800, height=400).generate(' '.join(words))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
st.pyplot()

# ===== Part 7: Save Cleaned Data =====
df.to_csv("cleaned_metadata.csv", index=False)
st.write("Cleaned data has been saved as `cleaned_metadata.csv`.")
