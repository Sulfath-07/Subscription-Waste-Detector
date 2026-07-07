SUBSCRIPTIONS = [
    "Netflix",
    "Spotify",
    "Amazon Prime",
    "Disney+",
    "Hotstar",
    "YouTube",
    "Adobe",
    "Canva",
    "ChatGPT",
    "Microsoft",
    "Apple",
    "Google One"
]

def detect_subscriptions(df):

    subscriptions = []

    # Check if required columns exist
    if "Description" not in df.columns or "Amount" not in df.columns:
        return subscriptions

    for _, row in df.iterrows():

        description = str(row["Description"])

        for service in SUBSCRIPTIONS:

            if service.lower() in description.lower():

                subscriptions.append({
                    "Service": service,
                    "Amount": float(row["Amount"])
                })

                # Prevent duplicate matches
                break

    return subscriptions