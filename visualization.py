import pandas as pd 
import matplotlib.pyplot as plt 


df = pd.read_csv("quotes_dataset.csv")
author_counts = df["Author"].value_counts().head(10)

author_counts.plot(kind="bar")
plt.title("Top 10 Authors by Number of Quotes")
plt.xlabel("Authors")
plt.ylabel("Number of Quotes")

plt.tight_layout()

plt.savefig("author_chart.png")

plt.show()