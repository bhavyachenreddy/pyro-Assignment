import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv(
    "ota_report_sample.csv",
    dtype={"TIMSI": str}
)

# Convert date columns
df["CDT"] = pd.to_datetime(df["CDT"], errors="coerce")
df["MDT"] = pd.to_datetime(df["MDT"], errors="coerce")

# Keep successfully delivered messages
delivered = df[
    (df["DLR_STATUS"].str.upper() == "DELIVERED") &
    (df["MDT"].notna())
]

# First creation time for each TIMSI
first_cdt = df.groupby("TIMSI")["CDT"].min()

# Last delivery time for each TIMSI
last_mdt = delivered.groupby("TIMSI")["MDT"].max()

# Calculate delivery time
result = pd.DataFrame({
    "first_cdt": first_cdt,
    "last_mdt": last_mdt
}).dropna()

result["seconds"] = (
    result["last_mdt"] - result["first_cdt"]
).dt.total_seconds()

# Keep valid delivery times
result = result[result["seconds"] >= 0]

# Define delivery slots
def get_slot(seconds):
    if seconds < 300:
        return "0-5 min"
    elif seconds < 600:
        return "5-10 min"
    elif seconds < 900:
        return "10-15 min"
    elif seconds < 3600:
        return "15-60 min"
    else:
        return "Over 60 min"

result["slot"] = result["seconds"].apply(get_slot)

# Define slot order
slot_order = [
    "0-5 min",
    "5-10 min",
    "10-15 min",
    "15-60 min",
    "Over 60 min"
]

# Calculate slot statistics
counts = (
    result["slot"]
    .value_counts()
    .reindex(slot_order, fill_value=0)
)

total = len(result)

if total > 0:
    percentage = counts / total * 100
else:
    percentage = counts * 0

cumulative = percentage.cumsum()

# Create output table
summary = pd.DataFrame({
    "TIMSI_Count": counts,
    "Percentage": percentage.round(2),
    "Cumulative_Percentage": cumulative.round(2)
})

print("\nOTA DELIVERY SLOT REPORT")
print(summary)

# Save bar chart
plt.figure(figsize=(9, 5))
plt.bar(summary.index, summary["Percentage"])

plt.xlabel("Delivery Slots")
plt.ylabel("Percentage")
plt.title("OTA SMS Delivery Performance")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("ota_slots.png")
plt.show()

print("\nChart saved as ota_slots.png")