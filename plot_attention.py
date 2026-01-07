import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("attention_data.csv")

# =========================
# Plot 1: Attention over time
# =========================
plt.figure()
plt.plot(df["time_sec"], df["attention_percentage"])
plt.xlabel("Time (seconds)")
plt.ylabel("Attention Percentage (%)")
plt.title("Attention Level Over Time")
plt.grid(True)

plt.savefig("attention_over_time.png")  # 🔥 SAVE IMAGE
plt.close()

# =========================
# Plot 2: Attentive vs Distracted
# =========================
counts = df["frame_attentive"].value_counts()

labels = ["Distracted", "Attentive"]
values = [counts.get(0, 0), counts.get(1, 0)]

plt.figure()
plt.bar(labels, values)
plt.xlabel("State")
plt.ylabel("Number of Frames")
plt.title("Attentive vs Distracted Frames")

plt.savefig("attention_distribution.png")  # 🔥 SAVE IMAGE
plt.close()

print("✅ Graphs saved as PNG files")
