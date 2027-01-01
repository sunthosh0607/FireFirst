
import ollama
from ddgs import DDGS
from datetime import datetime

MODEL = "qwen2.5:1.5b"

SYSTEM_PROMPT = """
You are FireFirst Research Agent.

Analyze the supplied web search results and prepare
a concise professional research report.

Rules:
- Use only supplied search information.
- Never invent facts, statistics or URLs.
- Mention important findings and trends.
- Clearly identify missing information.
- Use simple professional English.
- Keep the report concise and informative.
"""


def search_web(topic):

    print("\nSearching the web...")

    backends = ["duckduckgo", "brave", "yahoo"]
    errors = []

    for backend in backends:

        try:

            print(f"Trying backend: {backend}")

            results = DDGS(timeout=20).text(
                query=topic,
                region="wt-wt",
                safesearch="moderate",
                max_results=5,
                backend=backend
            )

            results = list(results) if results else []

            if results:

                print(f"\nSearch successful using {backend}!")
                print(f"Total results: {len(results)}")

                return results

            errors.append(f"{backend}: No results")

        except Exception as error:

            errors.append(f"{backend}: {str(error)}")
            print(f"{backend} failed. Trying next backend...")

    raise RuntimeError(
        "All web search backends failed:\n" +
        "\n".join(errors)
    )


def research(topic):

    print("\n====================================")
    print("       FIREFIRST RESEARCH AGENT")
    print("====================================")

    if not topic or not topic.strip():
        raise ValueError("Research topic cannot be empty.")

    topic = topic.strip()

    # STEP 1: Web Search
    search_results = search_web(topic)

    # STEP 2: Prepare Sources
    print("\nPreparing research information...")

    valid_results = []

    for result in search_results:

        url = result.get("href", "")

        if not url:
            continue

        valid_results.append({
            "title": result.get("title", "No title"),
            "url": url,
            "snippet": result.get("body", "No description")
        })

    if not valid_results:
        raise RuntimeError("No valid source URLs found.")

    web_context = ""

    for index, result in enumerate(valid_results, start=1):

        web_context += (
            f"\nSOURCE [{index}]\n"
            f"Title: {result['title']}\n"
            f"URL: {result['url']}\n"
            f"Information: {result['snippet']}\n"
        )

    # STEP 3: AI Research
    print("\nAI is analyzing web search results...")

    current_date = datetime.now().strftime("%d-%m-%Y")

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""
Research Topic: {topic}
Research Date: {current_date}

WEB SEARCH RESULTS:
{web_context}

Prepare a concise report with these sections:

1. Introduction
2. Latest Findings
3. Important Developments
4. Key Trends
5. Opportunities and Challenges
6. Future Possibilities
7. Information Requiring Verification
8. Conclusion

Use source references [1], [2] wherever relevant.
Use only the supplied information.
"""
            }
        ],
        options={
            "num_predict": 350,
            "temperature": 0.3
        }
    )

    research_report = response.message.content

    if not research_report or not research_report.strip():
        raise RuntimeError("AI generated empty research output.")

    # STEP 4: Attach Source URLs
    source_section = "\n\n========== WEB SOURCES ==========\n"

    for index, result in enumerate(valid_results, start=1):

        source_section += (
            f"\n[{index}] {result['title']}\n"
            f"URL: {result['url']}\n"
        )

    # STEP 5: Final Output
    final_result = f"""
FIREFIRST RESEARCH REPORT

Research Topic: {topic}
Research Date: {current_date}
Research Method: Web Search + Local AI Analysis
AI Model: {MODEL}

========== RESEARCH FINDINGS ==========

{research_report}

{source_section}

========== END OF RESEARCH ==========
"""

    print("\nResearch Completed Successfully!")
    print(f"Sources collected: {len(valid_results)}")

    return final_result


if __name__ == "__main__":

    print("\nFIREFIRST RESEARCH AGENT")

    topic = input("\nEnter research topic: ").strip()

    try:

        result = research(topic)

        print("\n========== RESEARCH RESULT ==========\n")
        print(result)

    except Exception as error:

        print("\nRESEARCH FAILED!")
        print("Reason:", error)
