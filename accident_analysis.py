# -----------------------------
# 1. Accidents by Hour
# -----------------------------
plt.figure(figsize=(10,5))
sns.countplot(data=df, x="Hour", palette="viridis")
plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.show()

# -----------------------------
# 2. Weather Conditions
# -----------------------------
plt.figure(figsize=(10,6))
sns.countplot(
    data=df,
    y="Weather_Conditions",
    order=df["Weather_Conditions"].value_counts().index,
    palette="coolwarm"
)
plt.title("Weather Conditions")
plt.tight_layout()
plt.show()

# -----------------------------
# 3. Road Surface Conditions
# -----------------------------
plt.figure(figsize=(10,6))
sns.countplot(
    data=df,
    y="Road_Surface_Conditions",
    order=df["Road_Surface_Conditions"].value_counts().index,
    palette="Set2"
)
plt.title("Road Surface Conditions")
plt.tight_layout()
plt.show()

# -----------------------------
# 4. Accident Severity
# -----------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Accident_Severity", palette="magma")
plt.title("Accident Severity")
plt.tight_layout()
plt.show()

# -----------------------------
# 5. Day of Week
# -----------------------------
plt.figure(figsize=(8,5))
sns.countplot(
    data=df,
    x="Day_of_Week",
    order=df["Day_of_Week"].value_counts().index,
    palette="pastel"
)
plt.title("Accidents by Day")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 6. Vehicle Type
# -----------------------------
plt.figure(figsize=(12,6))
sns.countplot(
    data=df,
    y="Vehicle_Type",
    order=df["Vehicle_Type"].value_counts().head(10).index,
    palette="rocket"
)
plt.title("Top 10 Vehicle Types")
plt.tight_layout()
plt.show()

# -----------------------------
# 7. Speed Limit
# -----------------------------
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Speed_limit", palette="crest")
plt.title("Accidents by Speed Limit")
plt.tight_layout()
plt.show()

# -----------------------------
# 8. Correlation Heatmap
# -----------------------------
numeric = df.select_dtypes(include=["int64","float64"])

plt.figure(figsize=(8,6))
sns.heatmap(
    numeric.corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# -----------------------------
# 9. Accident Hotspots
# -----------------------------
m = folium.Map(
    location=[df["Latitude"].mean(), df["Longitude"].mean()],
    zoom_start=7
)

heat_data = df[["Latitude","Longitude"]].dropna().values.tolist()

HeatMap(heat_data).add_to(m)

m.save("accident_hotspots.html")

print("Hotspot map saved as accident_hotspots.html")

# -----------------------------
# 10. Urban vs Rural
# -----------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="Urban_or_Rural_Area", palette="Set1")
plt.title("Urban vs Rural Accidents")
plt.tight_layout()
plt.show()

# -----------------------------
# Summary
# -----------------------------
print("\nTop Weather Conditions")
print(df["Weather_Conditions"].value_counts())

print("\nRoad Surface Conditions")
print(df["Road_Surface_Conditions"].value_counts())

print("\nAccident Severity")
print(df["Accident_Severity"].value_counts())

print("\nVehicle Types")
print(df["Vehicle_Type"].value_counts().head(10))