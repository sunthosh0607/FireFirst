
import json
import os
from datetime import datetime

HISTORY_FILE = "workflow_history.json"


def load_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_history(history):

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def add_history(topic, status, message=""):

    history = load_history()

    record = {
        "topic": topic,
        "date": datetime.now().strftime("%d-%m-%Y"),
        "time": datetime.now().strftime("%H:%M:%S"),
        "status": status,
        "message": message
    }

    history.append(record)

    save_history(history)

    print("\nWorkflow history saved!")


def view_history():

    history = load_history()

    if not history:
        print("\nNo workflow history available.")
        return

    print("\n========== WORKFLOW HISTORY ==========")

    for index, record in enumerate(history, start=1):

        print(f"\nWorkflow {index}")
        print("Topic:", record["topic"])
        print("Date:", record["date"])
        print("Time:", record["time"])
        print("Status:", record["status"])

        if record.get("message"):
            print("Message:", record["message"])


def show_statistics():

    history = load_history()

    total = len(history)

    successful = sum(
        1 for item in history
        if item["status"] == "SUCCESS"
    )

    failed = sum(
        1 for item in history
        if item["status"] == "FAILED"
    )

    print("\n========== WORKFLOW STATISTICS ==========")

    print("Total Workflows:", total)
    print("Successful Workflows:", successful)
    print("Failed Workflows:", failed)


if __name__ == "__main__":

    print("FireFirst History Manager Test")

    add_history(
        "Artificial Intelligence",
        "SUCCESS",
        "Test workflow"
    )

    view_history()

    show_statistics()
