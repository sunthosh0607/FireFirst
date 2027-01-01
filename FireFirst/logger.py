import os
from datetime import datetime


def log_event(agent_name, status, message=""):

    os.makedirs("logs", exist_ok=True)

    log_file = os.path.join("logs", "workflow.log")

    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    log_message = (
        f"[{current_time}] "
        f"[{agent_name}] "
        f"[{status}] "
        f"{message}\n"
    )

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(log_message)

    print(log_message.strip())


if __name__ == "__main__":

    print("🔥 FireFirst Logger Test")

    log_event(
        "Research Agent",
        "STARTED",
        "Research task started"
    )

    log_event(
        "Research Agent",
        "COMPLETED",
        "Research task completed"
    )

    log_event(
        "Analysis Agent",
        "STARTED",
        "Analysis task started"
    )

    print("\nLogger test completed!")