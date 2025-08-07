import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Student Performance Dashboard", layout="wide")

# Title
st.title("📚 Student Performance Dashboard")

# Load and clean data
@st.cache_data
def load_data():
    df = pd.read_csv("Student_Performance.csv")
    df.columns = [col.lower().strip() for col in df.columns]
    return df

df = load_data()

# Show column names and preview
st.sidebar.markdown("### 🧾 Dataset Columns")
st.sidebar.write(df.columns.tolist())
st.subheader("🔍 Dataset Preview")
st.dataframe(df.head())

# Sidebar: Select columns for gender, subject, and score
st.sidebar.header("🔧 Map Columns")
gender_col = st.sidebar.selectbox("Select Gender Column", options=df.columns)
subject_col = st.sidebar.selectbox("Select Subject Column", options=df.columns)
score_col = st.sidebar.selectbox("Select Score Column", options=df.columns)

# Sidebar filters
st.sidebar.header("🔍 Filter Data")
gender = st.sidebar.multiselect("Select Gender", options=df[gender_col].unique(), default=df[gender_col].unique())
subject = st.sidebar.multiselect("Select Subject", options=df[subject_col].unique(), default=df[subject_col].unique())

# Apply filters
filtered_df = df[(df[gender_col].isin(gender)) & (df[subject_col].isin(subject))]

# Show filtered data
st.subheader("📄 Filtered Data")
st.dataframe(filtered_df)

# Summary stats
st.subheader("📈 Summary Statistics")
st.write(filtered_df.describe())

# Visualizations
st.subheader("🎨 Performance by Subject")
fig, ax = plt.subplots()
sns.boxplot(data=filtered_df, x=subject_col, y=score_col, hue=gender_col, ax=ax)
st.pyplot(fig)

# Average score by gender
st.subheader("📊 Average Score by Gender")
avg_scores = filtered_df.groupby(gender_col)[score_col].mean().reset_index(name="Average Score")
st.bar_chart(avg_scores.set_index(gender_col))