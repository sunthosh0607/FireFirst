
import time

from research_agent import research
from analysis_agent import analyse
from verification_agent import verify
from report_agent import generate_report
from logger import log_event
from history_manager import add_history


def run_workflow(topic):

    workflow_start = time.perf_counter()
    agent_timings = {}

    print("\n====================================")
    print("       FIREFIRST MANAGER AGENT")
    print("====================================")

    log_event("Manager Agent", "STARTED", f"Task: {topic}")

    try:

        # Research Agent
        print("\n[1/4] Research Agent Started...")
        start = time.perf_counter()

        log_event("Research Agent", "STARTED")
        research_result = research(topic)

        if not research_result:
            raise ValueError("Research Agent returned empty output.")

        duration = time.perf_counter() - start
        agent_timings["Research Agent"] = duration

        log_event("Research Agent", "COMPLETED", f"Time: {duration:.2f} seconds")
        print(f"Research Completed! ({duration:.2f} seconds)")

        # Analysis Agent
        print("\n[2/4] Analysis Agent Started...")
        start = time.perf_counter()

        log_event("Analysis Agent", "STARTED")
        analysis_result = analyse(research_result)

        if not analysis_result:
            raise ValueError("Analysis Agent returned empty output.")

        duration = time.perf_counter() - start
        agent_timings["Analysis Agent"] = duration

        log_event("Analysis Agent", "COMPLETED", f"Time: {duration:.2f} seconds")
        print(f"Analysis Completed! ({duration:.2f} seconds)")

        # Verification Agent
        print("\n[3/4] Verification Agent Started...")
        start = time.perf_counter()

        log_event("Verification Agent", "STARTED")
        verification_result = verify(research_result, analysis_result)

        if not verification_result:
            raise ValueError("Verification Agent returned empty output.")

        duration = time.perf_counter() - start
        agent_timings["Verification Agent"] = duration

        log_event("Verification Agent", "COMPLETED", f"Time: {duration:.2f} seconds")
        print(f"Verification Completed! ({duration:.2f} seconds)")

        # Report Agent
        print("\n[4/4] Report Agent Started...")
        start = time.perf_counter()

        log_event("Report Agent", "STARTED")
        final_report = generate_report(
            topic,
            research_result,
            analysis_result,
            verification_result
        )

        if not final_report:
            raise ValueError("Report Agent returned empty output.")

        duration = time.perf_counter() - start
        agent_timings["Report Agent"] = duration

        log_event("Report Agent", "COMPLETED", f"Time: {duration:.2f} seconds")
        print(f"Report Completed! ({duration:.2f} seconds)")

        # Total execution time
        total_time = time.perf_counter() - workflow_start

        add_history(topic, "SUCCESS", "All agents completed successfully.")

        print("\n====================================")
        print("       AGENT EXECUTION SUMMARY")
        print("====================================")

        for agent, seconds in agent_timings.items():
            print(f"{agent}: {seconds:.2f} seconds")

        print("------------------------------------")
        print(f"Total Workflow Time: {total_time:.2f} seconds")

        log_event(
            "Manager Agent",
            "COMPLETED",
            f"Total execution time: {total_time:.2f} seconds"
        )

        print("\n====================================")
        print("       FIREFIRST WORKFLOW DONE")
        print("====================================")

        return final_report

    except Exception as error:

        total_time = time.perf_counter() - workflow_start

        print("\nWORKFLOW FAILED!")
        print("Error:", error)
        print(f"Time before failure: {total_time:.2f} seconds")

        add_history(topic, "FAILED", str(error))
        log_event("Manager Agent", "ERROR", str(error))

        return None
