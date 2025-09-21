import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from pathlib import Path

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research metadata (CSV or JSON).")

def _load_csv(path):
    return pd.read_csv(path)

def _load_json(path):
    try:
        return pd.read_json(path, orient="records")
    except Exception:
        return pd.read_json(path, lines=True)

def standardize(df):
    # rename possible variations
    if "publish_time" not in df.columns:
        for alt in ["publish_date","publishTime","date","published"]:
            if alt in df.columns:
                df = df.rename(columns={alt:"publish_time"})
                break
    if "journal" not in df.columns:
        for alt in ["journal_name","venue","source_journal"]:
            if alt in df.columns:
                df = df.rename(columns={alt:"journal"})
                break
    if "title" not in df.columns:
        for alt in ["paper_title","name"]:
            if alt in df.columns:
                df = df.rename(columns={alt:"title"})
                break
    if "source" not in df.columns:
        for alt in ["source_x","sourceName","source_name"]:
            if alt in df.columns:
                df = df.rename(columns={alt:"source"})
                break
    if "publish_time" in df.columns:
        df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
        df["year"] = df["publish_time"].dt.year
    else:
        df["year"] = None
    return df

@st.cache_data
def load_data(path):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"{p} not found")
    if p.suffix.lower()==".csv":
        df = _load_csv(p)
    elif p.suffix.lower() in [".json",".jsonl"]:
        df = _load_json(p)
    else:
        try: df = _load_csv(p)
        except: df = _load_json(p)
    return standardize(df)

with st.sidebar:
    data_choice = st.selectbox("Choose file", ["metadata_sample.csv","metadata.csv","metadata.json","CORD-19-research-challenge-metadata.json"])
    df = load_data(data_choice)
    if df["year"].notna().any():
        miny,maxy = int(df["year"].min()),int(df["year"].max())
    else:
        miny,maxy = 2019,2022
    year_range = st.slider("Year range", miny,maxy,(miny,maxy))
    topn = st.number_input("Top N journals",5,30,10)
    show_data = st.checkbox("Show sample",True)
    show_wc = st.checkbox("Wordcloud",True)

filtered = df.copy()
if "year" in filtered and filtered["year"].notna().any():
    filtered = filtered[(filtered["year"]>=year_range[0])&(filtered["year"]<=year_range[1])]

if show_data:
    st.subheader("Sample")
    cols = [c for c in ["title","journal","publish_time","authors","source"] if c in filtered]
    st.dataframe(filtered[cols].head(50))

st.subheader("Publications by Year")
if filtered["year"].notna().any():
    yc = filtered["year"].value_counts().sort_index()
    fig,ax=plt.subplots(); ax.bar(yc.index,yc.values); st.pyplot(fig)

if "journal" in filtered:
    st.subheader("Top Journals")
    tj = filtered["journal"].value_counts().head(int(topn))
    fig,ax=plt.subplots(); sns.barplot(x=tj.values,y=tj.index,ax=ax); st.pyplot(fig)

if "source" in filtered:
    st.subheader("Source Distribution")
    sc = filtered["source"].value_counts().head(15)
    fig,ax=plt.subplots(); ax.barh(sc.index,sc.values); st.pyplot(fig)

if show_wc and "title" in filtered:
    text = " ".join(filtered["title"].dropna().astype(str))
    if text.strip():
        wc = WordCloud(width=800,height=400).generate(text)
        fig,ax=plt.subplots(); ax.imshow(wc); ax.axis("off"); st.pyplot(fig)
