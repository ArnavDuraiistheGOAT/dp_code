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