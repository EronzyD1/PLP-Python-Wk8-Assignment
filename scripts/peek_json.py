import pandas as pd, argparse
ap=argparse.ArgumentParser(); ap.add_argument("--in",dest="infile",required=True)
ap.add_argument("--n",dest="n",type=int,default=5); args=ap.parse_args()
try: df=pd.read_json(args.infile,orient="records")
except: df=pd.read_json(args.infile,lines=True)
print("Columns:",df.columns.tolist()); print(df.head(args.n))
