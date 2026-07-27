import pandas as pd
print("===Pandas Series===")
score=(9827,7900,6200,4200)
players=pd.Series(score,index=["highfield", "Crimsons", "Charger", "Bluerose"])
print(players)
print()

print("===Pandas DataFrame===")
data={
    "Name":["highfield", "Crimsons", "Charger", "Bluerose"],
    "Level":[1,2,3,4,],
    "Score:":(9827,7900,6200,4200),
    "Wins":[20, 40, 80, 60]
}
df=pd.DataFrame(data)
print(df)
print()


print("===Reading and Loading a CSV file===")
full_df=pd.read_csv('leaderboard.csv')
print(full_df)
print()