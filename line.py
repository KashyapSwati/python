import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Prices.csv")
samsung = df[df["Compony"] == "Samsung"]
plt.plot(samsung["Model"],samsung["Price"])
plt.xlabel("Samsung models")
plt.ylabel("Prices($)")
plt.title("Line graph of samsung mobile prices")
plt.show()