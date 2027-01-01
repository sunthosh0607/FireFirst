
import os
import webbrowser

from manager_agent import run_workflow
from history_manager import view_history, show_statistics


def get_reports():

    reports_folder = "reports"

    if not os.path.exists(reports_folder):
        return []

    reports = [
        file for file in os.listdir(reports_folder)
        if file.endswith(".html")
    ]

    reports.sort(reverse=True)

    return reports


def view_previous_reports():

    reports = get_reports()

    if not reports:
        print("\nNo previous reports available.")
        return

    print("\n========== PREVIOUS REPORTS ==========")

    for index, report in enumerate(reports, start=1):
        print(f"{index}. {report}")

    try:

        choice = int(input("\nEnter report number to open (0 to go back): "))

        if choice == 0:
            return

        if 1 <= choice <= len(reports):

            file_path = os.path.abspath(
                os.path.join("reports", reports[choice - 1])
            )

            webbrowser.open(file_path)

            print("\nReport opened in browser!")

        else:
            print("\nInvalid report number.")

    except ValueError:
        print("\nEnter a valid number.")


def delete_previous_reports():

    reports = get_reports()

    if not reports:
        print("\nNo reports available.")
        return

    print("\n========== DELETE REPORTS ==========")

    for index, report in enumerate(reports, start=1):
        print(f"{index}. {report}")

    try:

        choice = int(input("\nEnter report number to delete (0 to cancel): "))

        if choice == 0:
            return

        if 1 <= choice <= len(reports):

            selected_report = reports[choice - 1]

            confirm = input(
                f"Delete {selected_report}? (yes/no): "
            )

            if confirm.lower() == "yes":

                file_path = os.path.join(
                    "reports",
                    selected_report
                )

                os.remove(file_path)

                print("\nReport deleted successfully!")

            else:
                print("\nDelete cancelled.")

        else:
            print("\nInvalid report number.")

    except ValueError:
        print("\nEnter a valid number.")


def main():

    print("\n====================================")
    print("       FIREFIRST AI SYSTEM")
    print("====================================")

    print("\nWelcome to FireFirst!")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Start New Research")
        print("2. View Previous Reports")
        print("3. Delete Previous Reports")
        print("4. View Workflow History")
        print("5. Workflow Statistics")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            topic = input("\nEnter research topic: ").strip()

            if topic:
                run_workflow(topic)
            else:
                print("\nPlease enter a valid topic.")

        elif choice == "2":

            view_previous_reports()

        elif choice == "3":

            delete_previous_reports()

        elif choice == "4":

            view_history()

        elif choice == "5":

            show_statistics()

        elif choice == "6":

            print("\nThank you for using FireFirst!")
            break

        else:

            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    main()
