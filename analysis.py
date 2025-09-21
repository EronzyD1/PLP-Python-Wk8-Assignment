import pandas as pd, matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter

FILES=["metadata.csv","metadata.json","CORD-19-research-challenge-metadata.json","metadata_sample.csv"]

def load():
    for f in FILES:
        p=Path(f)
        if p.exists():
            if p.suffix==".csv":
                return pd.read_csv(p)
            else:
                try: return pd.read_json(p,orient="records")
                except: return pd.read_json(p,lines=True)
    raise FileNotFoundError("No metadata file found.")

df=load()
print("Shape:",df.shape)
if "publish_time" in df.columns:
    df["publish_time"]=pd.to_datetime(df["publish_time"],errors="coerce")
    df["year"]=df["publish_time"].dt.year
    yc=df["year"].value_counts().sort_index()
    print("Year counts:\n",yc)
    plt.bar(yc.index,yc.values); plt.savefig("publications_by_year.png")
if "journal" in df.columns:
    print("Top journals:\n",df["journal"].value_counts().head(10))
if "title" in df.columns:
    words=" ".join(df["title"].dropna().astype(str)).lower().split()
    c=Counter(words); print("Top words:",c.most_common(20))
