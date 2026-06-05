import matplotlib.pyplot as plt   

fig, ax = plt.subplots(figsize=(10,5))

colors = ['#e74c3c', '#2ecc71']
values = [5, 4]
labels = ["Total games played", "Total games won"]

bars = ax.bar(labels, values, color=colors, edgecolor='white', width=0.2)

ax.set_title("Stats")
ax.set_ylabel("Number of games", fontsize=12)

# "De-junking" — remove visual clutter
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

fig.tight_layout()  # Prevent label cutoff
plt.show()