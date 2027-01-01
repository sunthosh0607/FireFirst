
import ollama

MODEL = "qwen2.5:1.5b"

SYSTEM_PROMPT = """
You are the FireFirst Professional Analysis Agent.

Your responsibility is to perform detailed analysis
using the research information provided.

ANALYSIS REQUIREMENTS:

1. Research Overview
   - Summarize the research information.
   - Identify the main subject.

2. Key Findings
   - Identify the most important findings.
   - Explain their significance.

3. Advantages
   - Identify supported benefits.
   - Explain their importance.

4. Disadvantages
   - Identify limitations and drawbacks.
   - Explain possible effects.

5. Opportunities
   - Identify possible opportunities.
   - Explain their potential value.

6. Challenges
   - Identify practical challenges.
   - Explain possible difficulties.

7. Impact Analysis
   - Analyse the potential impact.
   - Consider technical, economic and social
     aspects where relevant to the research.

8. Critical Insights
   - Identify important observations.
   - Explain relationships between findings.

9. Recommendations
   - Provide practical recommendations
     supported by the research.

10. Final Conclusion
    - Give a clear analytical conclusion.

IMPORTANT RULES:

- Use only the supplied research information.
- Do not invent facts, statistics or sources.
- Clearly identify missing information.
- Separate evidence from assumptions.
- Avoid repeating the same points.
- Use professional and understandable English.
- Provide meaningful explanations under every heading.
- Do not produce generic or irrelevant content.
"""


def analyse(research_data):

    print("\nFireFirst Analysis Agent Started...")

    if not research_data or not research_data.strip():
        raise ValueError("Research data cannot be empty.")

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
Analyse the following research information.

RESEARCH DATA:
{research_data}

Prepare a detailed professional analysis
following all the required sections.
"""
            }
        ],
        options={
            "num_predict": 900,
            "temperature": 0.3
        }
    )

    analysis_result = response.message.content

    if not analysis_result or not analysis_result.strip():
        raise ValueError("Analysis Agent generated empty output.")

    print("\nAnalysis Completed Successfully!")

    return analysis_result


if __name__ == "__main__":

    print("FIREFIRST PROFESSIONAL ANALYSIS AGENT")

    research_data = input(
        "\nEnter research information: "
    ).strip()

    try:

        result = analyse(research_data)

        print("\n========== ANALYSIS RESULT ==========\n")
        print(result)

    except Exception as error:

        print("\nAnalysis Failed:", error)
