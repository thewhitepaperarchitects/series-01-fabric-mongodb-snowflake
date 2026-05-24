"""
Data generator for The Whitepaper Architects — Series 01
Generates realistic logistics operational data into MongoDB

Run: python generator.py
"""

import os
import random
import schedule
import time
from datetime import datetime, timezone
from pymongo import MongoClient
from faker import Faker
from dotenv import load_dotenv

load_dotenv()

fake = Faker()
client = MongoClient(os.getenv("MONGODB_CONNECTION_STRING"))
db = client[os.getenv("MONGODB_DATABASE", "logistics_platform")]

CARRIERS = ["PostNord", "DHL", "Bring", "DB Schenker", "Fedex"]
STATUSES = ["pending", "confirmed", "in_transit", "delivered", "failed"]
CATEGORIES = ["electronics", "clothing", "furniture", "food", "books"]


def generate_order():
    """
    Order with nested line items and delivery_attempts sub-array.
    Sub-array deletions arrive as collection-level updates from MongoDB
    creating the production problem covered in EP03.
    """
    return {
        "order_id": fake.uuid4(),
        "customer_id": fake.uuid4(),
        "customer_email": fake.email(),
        "created_at": datetime.now(timezone.utc),
        "status": "pending",
        "carrier": random.choice(CARRIERS),
        "shipping_address": {
            "street": fake.street_address(),
            "city": fake.city(),
            "postal_code": fake.postcode(),
            "country": "NO"
        },
        "line_items": [
            {
                "product_id": fake.uuid4(),
                "product_name": fake.catch_phrase(),
                "category": random.choice(CATEGORIES),
                "quantity": random.randint(1, 10),
                "unit_price": round(random.uniform(10.0, 500.0), 2),
                "currency": "NOK"
            }
            for _ in range(random.randint(1, 5))
        ],
        "delivery_attempts": [],
        "total_amount": round(random.uniform(50.0, 2000.0), 2),
        "currency": "NOK",
        "sequence_number": int(datetime.now(timezone.utc).timestamp() * 1000),
        "schema_version": "1.0"
    }


def generate_response_event(order_id):
    """
    Carrier acknowledgement.
    Two can arrive simultaneously with different sequence numbers
    creating the ordering problem covered in EP04.
    """
    return {
        "event_id": fake.uuid4(),
        "order_id": order_id,
        "event_type": "carrier_response",
        "carrier": random.choice(CARRIERS),
        "response_code": random.choice(["ACCEPTED", "REJECTED", "PENDING"]),
        "received_at": datetime.now(timezone.utc),
        "sequence_number": int(datetime.now(timezone.utc).timestamp() * 1000),
        "schema_version": "1.0"
    }


def generate_delivery_event(order_id):
    """Delivery status update."""
    return {
        "event_id": fake.uuid4(),
        "order_id": order_id,
        "event_type": "delivery_update",
        "status": random.choice(STATUSES),
        "location": {
            "city": fake.city(),
            "country": "NO"
        },
        "timestamp": datetime.now(timezone.utc),
        "sequence_number": int(datetime.now(timezone.utc).timestamp() * 1000),
        "schema_version": "1.0"
    }


def insert_batch():
    """Insert a batch simulating real operational load."""
    events_per_minute = int(os.getenv("EVENTS_PER_MINUTE", 10))
    order_ids = []

    for _ in range(max(1, events_per_minute // 3)):
        order = generate_order()
        db.orders.insert_one(order)
        order_ids.append(order["order_id"])

    for order_id in order_ids:
        if random.random() > 0.3:
            db.response_events.insert_one(
                generate_response_event(order_id)
            )

    for order_id in order_ids:
        if random.random() > 0.5:
            delivery = generate_delivery_event(order_id)
            db.delivery_events.insert_one(delivery)
            db.orders.update_one(
                {"order_id": order_id},
                {
                    "$set": {"status": delivery["status"]},
                    "$push": {
                        "delivery_attempts": {
                            "attempt_id": delivery["event_id"],
                            "status": delivery["status"],
                            "timestamp": delivery["timestamp"]
                        }
                    }
                }
            )

    print(f"[{datetime.now().strftime('%H:%M:%S')}] "
          f"Inserted {len(order_ids)} orders")


def simulate_deletion():
    """
    Deletes a delivery attempt sub-array element.
    MongoDB fires update on parent — not delete on sub-array.
    Fabric ignores it. Silver holds stale data.
    This is the EP03 production problem.
    """
    order = db.orders.find_one(
        {"delivery_attempts": {"$not": {"$size": 0}}}
    )
    if order and order.get("delivery_attempts"):
        attempt = order["delivery_attempts"][0]
        db.orders.update_one(
            {"order_id": order["order_id"]},
            {"$pull": {"delivery_attempts": {
                "attempt_id": attempt["attempt_id"]
            }}}
        )
        print(f"[{datetime.now().strftime('%H:%M:%S')}] "
              f"Sub-array deletion fired — see EP03")


if __name__ == "__main__":
    print("The Whitepaper Architects — Series 01 data generator")
    print(f"Database: {os.getenv('MONGODB_DATABASE')}")
    print(f"Events per minute: {os.getenv('EVENTS_PER_MINUTE', 10)}")
    print("Press Ctrl+C to stop\n")

    insert_batch()
    schedule.every(1).minutes.do(insert_batch)
    schedule.every(3).minutes.do(simulate_deletion)

    while True:
        schedule.run_pending()
        time.sleep(1)
