import pandas as pd
import matplotlib.pyplot as mp
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
df=pd.read_csv("dude_perfect_100.csv")
df=df.sort_values("days_since_upload",ascending=False)
days=df["days_since_upload"]
days=list(days)
views=df["views"]
views=list(views)
mp.xlabel("Days since uploaded")
mp.ylabel("Views (Multiply by ten Million)")
mp.title("Analysis of Dude Perfect's Last 100 Videos")
mp.gca().invert_xaxis()
mp.plot(days,views)
popular_video_views = 37000000
low_videos=8000000
for x,row in df.iterrows():
    if row['views'] >= popular_video_views:
        mp.annotate(row['name'], (row['days_since_upload'], row['views']))
for x,row in df.iterrows():
    if row['views'] <= low_videos and row['days_since_upload']>1000:
        mp.annotate(row['name'], (row['days_since_upload'], row['views']))
low_list=[]
for x,row in df.iterrows():
    if row['views'] <= low_videos and row['days_since_upload']<1000:
        low_list.append(row)
low_list=pd.DataFrame(low_list)
low_list