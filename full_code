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
        #mp.annotate(row['name'], (row['days_since_upload'], row['views']))
for x,row in df.iterrows():
    if row['views'] <= low_videos and row['days_since_upload']>1000:
        #mp.annotate(row['name'], (row['days_since_upload'], row['views']))
low_list=[]
for x,row in df.iterrows():
    if row['views'] <= low_videos and row['days_since_upload']<1000:
        low_list.append(row)
low_list=pd.DataFrame(low_list)
low_list
avg_dur=0
for x in low_list["duration_sec"]:
    avg_dur+=x
avg_dur/=len(low_list)
avg_dur
dur_whole=0
for x in df["duration_sec"]:
    dur_whole+=x
dur_whole/=len(df)
dur_whole,avg_dur
high_list=[]
for x,row in df.iterrows():
    if row['views'] >= popular_video_views:
        high_list.append(row)
high_list=pd.DataFrame(high_list)
high_dur=0
for x in high_list["duration_sec"]:
    high_dur+=x
high_dur/=len(high_list)
high_dur
df_num=pd.get_dummies(df,columns=["category"])
model = LinearRegression()
d=["duration_sec","collab","days_since_upload","category_Battle","category_Bucket List","category_Other / Stunt","category_Overtime","category_Stereotypes","category_Trick Shots","category_World Records"]
x=df_num[d]
views=df_num[["views"]]
model.fit(x,views)
duration_sec=float(input("Input amount of seconds video is: "))
collab = int(input("Was there a collab? (1 for Yes, 0 for No): "))
days_since_upload = float(input("Input days since uploaded: "))
print("\nSelect the video category (1 for Yes, 0 for No):")
battle = int(input("Battle (1/0): "))
bucket = int(input("Bucket List (1/0): "))
stunt = int(input("Other / Stunt (1/0): "))
overtime = int(input("Overtime (1/0): "))
stereotypes = int(input("Stereotypes (1/0): "))
trick = int(input("Trick Shots (1/0): "))
world = int(input("World Records (1/0): "))
y = (
    (-3662.48 * duration_sec)
    + (2187220.50 * collab)
    + (8640.01 * days_since_upload)
    + (3531003.04 * battle)
    + (-2922815.98 * bucket)
    + (1816913.14 * stunt)
    + (-415667.76 * overtime)
    + (6056505.02 * stereotypes)
    + (1037182.47 * trick)
    + (-9103119.92 * world)
    + 9878546.19
)
y
