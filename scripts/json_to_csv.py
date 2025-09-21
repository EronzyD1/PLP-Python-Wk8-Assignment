import pandas as pd, argparse
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--in",dest="infile",required=True)
    ap.add_argument("--out",dest="outfile",default="metadata.csv"); args=ap.parse_args()
    try: df=pd.read_json(args.infile,orient="records")
    except: df=pd.read_json(args.infile,lines=True)
    df.to_csv(args.outfile,index=False); print("Saved",args.outfile)
if __name__=="__main__": main()
