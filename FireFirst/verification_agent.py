
import ollama

MODEL = "qwen2.5:1.5b"

SYSTEM_PROMPT = """
You are the FireFirst Professional Verification Agent.

Your responsibility is to evaluate the accuracy,
consistency and reliability of the analysis
against the supplied research information.

VERIFICATION TASKS:

1. Supported Information
   - Identify analysis claims supported by research.
   - Explain the supporting evidence.

2. Unsupported Claims
   - Identify claims without research evidence.
   - Explain why they are unsupported.

3. Missing Information
   - Identify important missing details.
   - Highlight areas requiring further research.

4. Contradiction Detection
   - Find contradictions between research and analysis.
   - Explain conflicting statements.

5. Possible Errors
   - Identify incorrect interpretations.
   - Highlight misleading or unclear statements.

6. Source Assessment
   - Check whether source references are provided.
   - Identify missing or unclear source information.
   - Do not assume that a URL proves a claim.

7. Reliability Assessment
   - Evaluate how well the analysis is supported.
   - Explain the limitations of the available evidence.

8. Improvement Suggestions
   - Suggest corrections for unsupported statements.
   - Recommend additional information where necessary.

9. Final Verification Status
   Choose one:
   - SUPPORTED: Analysis is adequately supported
     by the supplied research.
   - PARTIALLY SUPPORTED: Some claims are supported,
     but important gaps remain.
   - INSUFFICIENT EVIDENCE: Available research
     is insufficient to assess the analysis.

IMPORTANT RULES:

- Compare only the supplied research and analysis.
- Never invent facts or external evidence.
- Do not claim independent fact-checking.
- Distinguish unsupported claims from false claims.
- Do not mark a claim false merely because
  evidence is missing.
- Be objective and precise.
- Use professional English.
- Clearly explain uncertainty.
"""


def verify(research_data, analysis_data):

    print("\nFireFirst Verification Agent Started...")

    if not research_data or not research_data.strip():
        raise ValueError("Research data cannot be empty.")

    if not analysis_data or not analysis_data.strip():
        raise ValueError("Analysis data cannot be empty.")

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
RESEARCH INFORMATION:

{research_data}

ANALYSIS INFORMATION:

{analysis_data}

Perform a detailed verification.

Follow all nine verification tasks.
Provide evidence-based observations.
Finish with one clear verification status.
"""
            }
        ],
        options={
            "num_predict": 900,
            "temperature": 0.2
        }
    )

    verification_result = response.message.content

    if not verification_result or not verification_result.strip():
        raise ValueError("Verification Agent generated empty output.")

    print("\nVerification Completed Successfully!")

    return verification_result


if __name__ == "__main__":

    print("FIREFIRST PROFESSIONAL VERIFICATION AGENT")

    research_data = input(
        "\nEnter research information: "
    ).strip()

    analysis_data = input(
        "\nEnter analysis information: "
    ).strip()

    try:

        result = verify(research_data, analysis_data)

        print("\n========== VERIFICATION RESULT ==========\n")
        print(result)

    except Exception as error:

        print("\nVerification Failed:", error)
