
import ollama
import os
import re
import webbrowser
from datetime import datetime
from html import escape

MODEL = "qwen2.5:1.5b"


def clean_html_content(content):

    content = content.strip()

    # Remove Markdown code fences if generated
    content = re.sub(r"^```html\s*", "", content, flags=re.IGNORECASE)
    content = re.sub(r"^```\s*", "", content)
    content = re.sub(r"\s*```$", "", content)

    return content.strip()


def generate_report(topic, research_data, analysis_data, verification_data):

    print("\nFireFirst Report Agent Started...")

    if not topic or not topic.strip():
        raise ValueError("Research topic cannot be empty.")

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
You are the FireFirst Professional Report Generation Agent.

Generate a professional, detailed HTML research report.

Use the following sections:

1. Executive Summary
2. Introduction
3. Research Findings
4. Analysis and Insights
5. Advantages and Disadvantages
6. Opportunities and Challenges
7. Verification Results
8. Recommendations
9. Conclusion
10. Source References

REPORT RULES:

- Use valid HTML body elements only.
- Use h2 and h3 headings.
- Use paragraphs and unordered lists.
- Use tables only when useful.
- Do not generate html, head or body tags.
- Do not invent facts, statistics or sources.
- Preserve source URLs supplied in research data.
- Clearly explain unsupported claims.
- Mention limitations of AI-generated research.
- Keep the report professional and readable.
- Avoid repeating the same information.
- Use the supplied research, analysis and
  verification information.
- Return only HTML body content.
"""
            },
            {
                "role": "user",
                "content": f"""
RESEARCH TOPIC:
{topic}

RESEARCH INFORMATION:
{research_data}

ANALYSIS INFORMATION:
{analysis_data}

VERIFICATION INFORMATION:
{verification_data}

Generate the final professional HTML report.
"""
            }
        ],
        options={
            "num_predict": 1800,
            "temperature": 0.2
        }
    )

    report_content = clean_html_content(
        response.message.content
    )

    if not report_content:
        raise ValueError("Report generation returned empty content.")

    os.makedirs("reports", exist_ok=True)

    generated_at = datetime.now()

    timestamp = generated_at.strftime("%Y%m%d_%H%M%S")

    filename = f"FireFirst_Report_{timestamp}.html"

    file_path = os.path.abspath(
        os.path.join("reports", filename)
    )

    safe_topic = escape(topic)

    safe_date = generated_at.strftime("%d-%m-%Y")
    safe_time = generated_at.strftime("%H:%M:%S")

    html_content = f"""
<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>FireFirst Research Report</title>

    <style>

        * {{
            box-sizing: border-box;
        }}

        body {{
            font-family: Arial, Helvetica, sans-serif;
            background: #eef1f5;
            margin: 0;
            padding: 30px 15px;
            color: #263238;
            line-height: 1.8;
        }}

        .container {{
            max-width: 1000px;
            margin: auto;
            background: white;
            padding: 45px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        }}

        .header {{
            background: #173b70;
            color: white;
            padding: 35px 20px;
            text-align: center;
            border-radius: 10px;
        }}

        .header h1 {{
            font-size: 34px;
            margin: 0;
            letter-spacing: 3px;
        }}

        .header p {{
            margin-bottom: 0;
            font-size: 16px;
        }}

        .metadata {{
            background: #f0f4fa;
            padding: 22px;
            margin-top: 25px;
            border-left: 5px solid #173b70;
            border-radius: 6px;
        }}

        .metadata h2 {{
            margin-top: 0;
            color: #173b70;
        }}

        h2 {{
            color: #173b70;
            border-bottom: 2px solid #dce5f0;
            padding-bottom: 8px;
            margin-top: 35px;
        }}

        h3 {{
            color: #28558c;
            margin-top: 22px;
        }}

        p {{
            text-align: justify;
        }}

        li {{
            margin-bottom: 8px;
        }}

        a {{
            color: #1765a5;
            overflow-wrap: anywhere;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}

        th, td {{
            border: 1px solid #dce2e9;
            padding: 12px;
            text-align: left;
        }}

        th {{
            background: #eaf0f8;
        }}

        .notice {{
            background: #fff8e7;
            border-left: 4px solid #d69e24;
            padding: 15px;
            margin-top: 25px;
        }}

        .footer {{
            text-align: center;
            color: #777;
            margin-top: 45px;
            border-top: 1px solid #ddd;
            padding-top: 20px;
            font-size: 13px;
        }}

        .print-button {{
            display: block;
            margin: 25px auto;
            padding: 12px 25px;
            background: #173b70;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 15px;
        }}

        @media print {{

            body {{
                background: white;
                padding: 0;
            }}

            .container {{
                box-shadow: none;
                padding: 15px;
            }}

            .print-button {{
                display: none;
            }}

        }}

        @media(max-width: 600px) {{

            .container {{
                padding: 20px;
            }}

            .header h1 {{
                font-size: 26px;
            }}

        }}

    </style>

</head>

<body>

    <div class="container">

        <div class="header">

            <h1>FIREFIRST</h1>

            <p>Multi-Agent AI Research Report</p>

            <p>Research and Analytical Report</p>

        </div>

        <div class="metadata">

            <h2>Report Information</h2>

            <p><b>Research Topic:</b> {safe_topic}</p>

            <p><b>Generated Date:</b> {safe_date}</p>

            <p><b>Generated Time:</b> {safe_time}</p>

            <p><b>AI Model:</b> {MODEL}</p>

            <p><b>System:</b> FireFirst Multi-Agent AI System</p>

            <p><b>Agents:</b> Research, Analysis, Verification, Report</p>

        </div>

        <div class="content">

            {report_content}

        </div>

        <div class="notice">

            <b>Research Disclaimer:</b>

            This report is AI-generated using the supplied
            research information. Verification checks assess
            consistency with that information and do not
            independently establish factual accuracy.

        </div>

        <button class="print-button" onclick="window.print()">
            Print / Save as PDF
        </button>

        <div class="footer">

            <p>Generated by FireFirst Multi-Agent AI System</p>

            <p>Automated Research | Analysis | Verification | Reporting</p>

        </div>

    </div>

</body>

</html>
"""

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(html_content)

    print("\nProfessional HTML report saved!")
    print("Location:", file_path)

    webbrowser.open("file://" + file_path)

    print("\nReport opened in browser!")

    return report_content


if __name__ == "__main__":

    topic = input("Enter research topic: ").strip()

    research_data = input("Enter research data: ").strip()

    analysis_data = input("Enter analysis data: ").strip()

    verification_data = input("Enter verification data: ").strip()

    try:

        generate_report(
            topic,
            research_data,
            analysis_data,
            verification_data
        )

    except Exception as error:

        print("\nReport Generation Failed:", error)
