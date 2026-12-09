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
