import pandas as pd
import matplotlib.pyplot as plt

# Read similarity report
df = pd.read_csv("../data/similarity_report.csv")

# Boxplot of similarity scores
plt.figure(figsize=(6,4))
plt.boxplot(df["similarity"], vert=True, patch_artist=True, labels=['Similarity Scores'])
plt.title("Distribution of Similarity Scores")
plt.ylabel("Similarity Score (%)")
plt.grid(True)
plt.savefig("../data/similarity_boxplot.png")
plt.show()

# Bar chart of suspicious vs normal
counts = df['suspicious'].value_counts()
plt.figure(figsize=(5,4))
plt.bar(['Normal', 'Suspicious'], [counts.get(False,0), counts.get(True,0)], color=['green','red'])
plt.title("Normal vs Suspicious Answers")
plt.ylabel("Number of Comparisons")
plt.savefig("../data/suspicious_bar_chart.png")
plt.show()

print("Charts saved as similarity_boxplot.png and suspicious_bar_chart.png in data folder")
