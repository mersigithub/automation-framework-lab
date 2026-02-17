# tools/ai_failure_summary.py

import re
from pathlib import Path
import os
import csv

# Optional AI integration
import openai

# ---------------- Configuration ----------------
summary_dir = Path(__file__).parent.parent / "target" / "surefire-reports"
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")  # make sure you exported it
USE_AI_SUMMARY = True  # Change to False to skip AI summary
# ------------------------------------------------

openai.api_key = OPENAI_API_KEY

# Find all .txt report files
txt_files = list(summary_dir.glob("*.txt"))

if not txt_files:
    print(f"Error: No test summary files found in {summary_dir}")
    exit(1)

all_results = []

for summary_file in txt_files:
    with open(summary_file, "r") as f:
        report_text = f.read()

    # Extract test summary numbers
    total_tests = int(re.search(r"Tests run:\s*(\d+)", report_text).group(1))
    failures = int(re.search(r"Failures:\s*(\d+)", report_text).group(1))
    errors = int(re.search(r"Errors:\s*(\d+)", report_text).group(1))
    passed = total_tests - failures - errors

    # Identify flaky tests (failures or errors)
    flaky_tests = []
    for line in report_text.splitlines():
        if "<<< FAILURE!" in line or "<<< ERROR!" in line:
            flaky_tests.append(line.strip())

    # Print summary
    print(f"==== TEST SUMMARY: {summary_file.name} ====")
    print(f"Total: {total_tests}, Passed: {passed}, Failures: {failures}, Errors: {errors}")
    if flaky_tests:
        print("Potentially flaky tests:")
        for t in flaky_tests:
            print("-", t)
    else:
        print("No flaky tests detected.")
    print()

    all_results.append({
        "report": summary_file.name,
        "total": total_tests,
        "passed": passed,
        "failures": failures,
        "errors": errors,
        "flaky_tests": "; ".join(flaky_tests)
    })

    # Optional: AI summary using new OpenAI API
    if USE_AI_SUMMARY and flaky_tests and OPENAI_API_KEY:
        prompt = f"""
        Summarize the following test failures and provide possible reasons for flakiness:

        {report_text}
        """
        try:
            response = openai.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )
            ai_summary = response.choices[0].message.content
            print("==== AI FAILURE SUMMARY ====")
            print(ai_summary)
            print()
        except Exception as e:
            print("Error generating AI summary:", e)

# Save CSV summary
csv_file = Path(__file__).parent.parent / "target" / "test_summary.csv"
with open(csv_file, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["report", "total", "passed", "failures", "errors", "flaky_tests"])
    writer.writeheader()
    writer.writerows(all_results)

print(f"CSV summary saved to: {csv_file}")