import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("prices.csv")
plt.scatter(df["Model"],df["Price"])
plt.xlabel("Model")
plt.ylabel("price ($)")
plt.title("Scatter Plot Of Mobile Prices")
plt.xticks(rotation = 45)
plt.show()
