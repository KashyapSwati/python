import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Prices.csv")
Apple = df[df["Compony"] == "Apple"]
plt.plot(Apple["Model"],Apple["Price"])
plt.xlabel("Apple models")
plt.ylabel("Prices($)")
plt.title("Line graph of Apple mobile prices")
plt.show()