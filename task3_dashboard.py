import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("taxis_cleaned.csv", parse_dates=["pickup"])
fig, ax = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("NYC Taxi Trips Dashboard", fontsize=18)

df.groupby("pickup_borough")["total"].sum().sort_values().plot.barh(ax=ax[0, 0], color="teal")
ax[0, 0].set(title="Revenue by pickup borough", xlabel="Total ($)", ylabel="")

daily = df[df["pickup"] >= "2019-03-01"].set_index("pickup").resample("D").size()
ax[0, 1].plot(daily.index, daily.values, label="Trips", color="navy")
ax[0, 1].set(title="Daily trips", xlabel="Date", ylabel="Trips")
ax[0, 1].tick_params(axis="x", rotation=45); ax[0, 1].legend()

pay = df["payment"].value_counts()
ax[0, 2].pie(pay, autopct="%1.1f%%", startangle=90)
ax[0, 2].legend(pay.index, loc="lower left"); ax[0, 2].set_title("Payment methods")

ax[1, 0].hist(df["fare"], bins=40, color="coral", edgecolor="white")
ax[1, 0].set(title="Fare distribution", xlabel="Fare ($)", ylabel="Trips")

for colour, group in df.groupby("color"):
    ax[1, 1].scatter(group["distance"], group["fare"], s=8, alpha=0.5, label=colour,
                     c="gold" if colour == "yellow" else "green")
ax[1, 1].set(title="Distance vs fare", xlabel="Miles", ylabel="Fare ($)"); ax[1, 1].legend(title="Taxi")

df.groupby("hour").size().plot.bar(ax=ax[1, 2], color="slateblue")
ax[1, 2].set(title="Trips by hour", xlabel="Hour", ylabel="Trips")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=150)
plt.show()
