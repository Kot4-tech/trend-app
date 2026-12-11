import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

b = ["us", "gb", "de"]
plt.figure(figsize=(10, 5))
for d in b:
    a = pd.read_csv(f"data/chiikawa_{d}.csv", index_col=0, parse_dates=True)
    plt.plot(a.index, a["chiikawa"].values, label=d.upper())
plt.title("chiikawa - Google Trends interest over time (12 months)")
plt.ylabel("relative interest (0-100)")
plt.legend()
plt.tight_layout()
plt.savefig("data/trends_chiikawa.png", dpi=150)
print("saved data/trends_chiikawa.png")