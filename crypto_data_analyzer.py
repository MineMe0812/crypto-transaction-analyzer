import pandas as pd

df = pd.read_csv("crypto_analysis.csv")
buy_amounts = df[df["type"] == "BUY"].groupby("coin")["amount"].sum()
sell_amounts = df[df["type"] == "SELL"].groupby("coin")["amount"].sum()
sell_amounts = sell_amounts.reindex(buy_amounts.index, fill_value=0)
net_amounts = (buy_amounts - sell_amounts).fillna(0)

df["transaction_value"] = df["amount"] * df["price"] 
print(df.loc[df["transaction_value"].idxmax(), ["coin", "transaction_value"]])
print(df.groupby("coin")["transaction_value"].sum())