import pandas as pd

# Load dataset
df = pd.read_csv("Security_Logs.csv")

# Convert Event IDs to numeric
df["Id"] = pd.to_numeric(df["Id"], errors="coerce")

# Convert timestamps
df["TimeCreated"] = pd.to_datetime(
    df["TimeCreated"],
    dayfirst=True,
    errors="coerce"
)

print("\n========== SYSTEM LOG ANALYSIS ==========")

# 1. Total Events
print("\nTotal Events:", len(df))

# 2. Event Distribution
print("\n========== EVENT DISTRIBUTION ==========")

event_counts = df["Id"].value_counts()

print(event_counts)

# 3. Event Classification
event_names = {
    4624: "Successful Login",
    4625: "Failed Login",
    4672: "Special Privileges Assigned",
    4798: "User Group Enumeration",
    4799: "Local Group Enumeration",
    5379: "Credential Manager Access",
    5382: "Credential Vault Access"
}

print("\n========== EVENT CLASSIFICATION ==========")

for event_id, count in event_counts.items():

    name = event_names.get(
        int(event_id),
        "Other Event"
    )

    print(f"{int(event_id)} - {name}: {count}")

# 4. Failed Login Analysis
failed_logins = len(df[df["Id"] == 4625])

print("\n========== LOGIN ANALYSIS ==========")

print("Failed Login Attempts:", failed_logins)

successful_logins = len(df[df["Id"] == 4624])

print("Successful Login Events:", successful_logins)

# 5. Credential Access Analysis
credential_access = len(
    df[df["Id"].isin([5379, 5382])]
)

print("\nCredential Access Events:", credential_access)

# 6. Privilege Analysis
privilege_events = len(df[df["Id"] == 4672])

print("Special Privilege Events:", privilege_events)

# 7. Timeline Analysis
print("\n========== TIMELINE ANALYSIS ==========")

print("First Event:", df["TimeCreated"].min())

print("Last Event:", df["TimeCreated"].max())

# 8. Security Recommendations
print("\n========== SECURITY RECOMMENDATIONS ==========")

print("1. Review repeated credential access events.")

print("2. Verify privileged account activities.")

print("3. Monitor unusual user group enumeration.")

print("4. Investigate unexpected successful logins.")

print("5. Enable monitoring for failed login attempts.")

print("\n========== ANALYSIS COMPLETED ==========")