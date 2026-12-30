import random
import pandas as pd
from pathlib import Path

random.seed(42)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/raw/tickets.csv"

templates = {
    "Technical Support": [
        ("Application crashes", "The application crashes when I try to access the dashboard."),
        ("Login issue", "I cannot log in to the application using my credentials."),
        ("System error", "An unexpected system error appears while processing my request."),
        ("Performance issue", "The application is responding very slowly."),
        ("Installation problem", "I am unable to install the latest application update.")
    ],
    "Product Support": [
        ("Product feature issue", "A product feature is not working as expected."),
        ("Configuration help", "I need assistance configuring the product."),
        ("Product usage", "Please explain how to use this product feature."),
        ("Product compatibility", "The product is not compatible with my current setup."),
        ("Product documentation", "I need documentation for the product functionality.")
    ],
    "Customer Service": [
        ("General enquiry", "I need assistance with my recent service request."),
        ("Account information", "Please help me update my account information."),
        ("Service complaint", "I am unhappy with the service I received."),
        ("Request for assistance", "I need help resolving an issue with my account."),
        ("Service information", "Please provide information about the available services.")
    ],
    "IT Support": [
        ("Network connectivity", "My computer cannot connect to the office network."),
        ("Email access", "I am unable to access my work email account."),
        ("Hardware issue", "My computer hardware is not functioning properly."),
        ("VPN problem", "The VPN connection fails when I work remotely."),
        ("Software installation", "I need help installing software on my workstation.")
    ],
    "Billing and Payments": [
        ("Payment failure", "My payment transaction failed but the amount was deducted."),
        ("Invoice request", "Please provide a copy of my latest invoice."),
        ("Incorrect billing", "The amount shown on my bill appears to be incorrect."),
        ("Refund status", "I would like to know the status of my refund."),
        ("Payment confirmation", "I have not received confirmation for my payment.")
    ],
    "Returns and Exchanges": [
        ("Return request", "I want to return the product I recently purchased."),
        ("Exchange request", "I would like to exchange my product for another item."),
        ("Damaged product", "The product I received was damaged."),
        ("Wrong item delivered", "I received an item different from what I ordered."),
        ("Return status", "Please provide an update on my return request.")
    ]
}

rows = []

for queue, examples in templates.items():
    for i in range(100):
        subject, description = random.choice(examples)
        rows.append({
            "ticket_id": f"TKT-{len(rows)+1:04d}",
            "subject": subject,
            "description": description,
            "queue": queue
        })

random.shuffle(rows)

df = pd.DataFrame(rows)
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT, index=False)

print("Dataset created:", OUTPUT)
print("Total records:", len(df))
print("\nQueue distribution:")
print(df["queue"].value_counts())
print("\nFile size:", OUTPUT.stat().st_size)
