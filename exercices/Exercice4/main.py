import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


users = pd.read_csv("users.csv")
movies = pd.read_csv("movies.csv")
history = pd.read_csv("watch_history.csv")

users_infos = users[["user_id", "first_name", "country", "subscription_plan"]]

movies_infos = movies[["movie_id", "title", "content_type", "genre_primary", "genre_secondary"]]

history_infos = history[["user_id", "movie_id", "device_type", "watch_duration_minutes", "watch_date"]]

df = history_infos.merge(
    users_infos,
    on="user_id",
    how="left"
)

df = df.merge(
    movies_infos,
    on="movie_id",
    how="left"
)

# df = df.sample(n=500, random_state=42).copy()

print("========================== REPORT ==========================")
print(f"Total watch time: {df["watch_duration_minutes"].sum()} mins")
print(f"Average viewing-session length: {df["watch_duration_minutes"].mean()} mins")
print(f"Median viewing-session length: {df["watch_duration_minutes"].median()} mins")

genre_watch_time = df.groupby("genre_primary")["watch_duration_minutes"].sum()
print(f"Genre with most viewing time is: '{genre_watch_time.idxmax()}' with toatl of {genre_watch_time.max()} mins")

genre_sessions = df.groupby("genre_primary")["user_id"].count()
print(f"Genre with most sessions: '{genre_sessions.idxmax()}'")

devices = df.groupby("device_type")["device_type"].count()
print(f"Most used device: '{devices.idxmax()}'")

device_watch_time = df.groupby("device_type")["watch_duration_minutes"].sum()
print(f"Device producing most watch time: '{device_watch_time.idxmax()}'")

subscription_watch_time_avg = df.groupby("subscription_plan")["watch_duration_minutes"].mean()
print(subscription_watch_time_avg)

country_watch_time = df.groupby("country")["watch_duration_minutes"].sum()
print(f"Country producing most watch time: '{country_watch_time.idxmax()}'")

country_users = users_infos.groupby("country")["user_id"].nunique()
print(f"Country with most users is '{country_users.idxmax()}' with total of {country_users.max()} users.")

day_watch_time = df.groupby("watch_date")["watch_duration_minutes"].sum()
print(f"Day with most acitvity is '{day_watch_time.idxmax()}' with toatl of {day_watch_time.max()} mins")

subscription_watch_time = df.groupby("subscription_plan")["watch_duration_minutes"].sum()
print(f"Subscription producing most watch time: '{subscription_watch_time.idxmax()}'")

# Keep only viewing sessions from Premium subscribers.
premium_sessions = df[
    df["subscription_plan"] == "Premium"
]

# Count how many Premium viewing sessions belong to each genre.
genre_premium = premium_sessions.groupby(
    "genre_primary"
).size()

print(
    f"Most popular genre among Premium users "
    f"by number of viewing sessions: "
    f"'{genre_premium.idxmax()}' "
    f"with {genre_premium.max()} sessions"
)
print("============================================================")

genre_watch_time = genre_watch_time.sort_values()

plt.figure(figsize=(10, 7))

plt.barh(
    genre_watch_time.index,
    genre_watch_time.values
)

plt.title("Total Watch Time by Genre")
plt.xlabel("Watch Time (minutes)")
plt.ylabel("Genre")

plt.tight_layout()
plt.show()
# --------------------------------------------------------------------------------------------------------

# Convert the date column into real datetime values.
df["watch_date"] = pd.to_datetime(
    df["watch_date"],
    errors="coerce"
)

# Keep only rows with valid dates for time-based analysis.
valid_date_df = df.dropna(subset=["watch_date"]).copy()

# Convert each date into its month.
valid_date_df["watch_month"] = (
    valid_date_df["watch_date"]
    .dt.to_period("M")
    .dt.to_timestamp()
)

# Sum all viewing minutes inside each month.
monthly_watch_time = (
    valid_date_df
    .groupby("watch_month")["watch_duration_minutes"]
    .sum()
    .sort_index()
)

# Plot the monthly trend.
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_watch_time.index,
    monthly_watch_time.values,
    marker="o"
)

plt.title("Monthly Viewing Activity")
plt.xlabel("Month")
plt.ylabel("Total Watch Time (minutes)")

# Show a readable date label every 2 months.
ax = plt.gca()
ax.xaxis.set_major_locator(
    mdates.MonthLocator(interval=2)
)
ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

plt.xticks(rotation=45, ha="right")

plt.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.show()
