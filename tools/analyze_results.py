import os
import xml.etree.ElementTree as ET
from collections import defaultdict

# Path to Maven Surefire test reports
REPORT_DIR = "../target/surefire-reports"

def analyze_results():
    test_summary = defaultdict(lambda: {"passed": 0, "failed": 0, "errors": 0})
    
    total_tests = 0

    # Loop through XML files in the report directory
    for file in os.listdir(REPORT_DIR):
        if file.endswith(".xml"):
            path = os.path.join(REPORT_DIR, file)
            try:
                tree = ET.parse(path)
                root = tree.getroot()
                for testcase in root.findall("testcase"):
                    name = testcase.attrib.get("name")
                    total_tests += 1

                    if testcase.find("failure") is not None:
                        test_summary[name]["failed"] += 1
                    elif testcase.find("error") is not None:
                        test_summary[name]["errors"] += 1
                    else:
                        test_summary[name]["passed"] += 1
            except ET.ParseError:
                print(f"WARNING: Could not parse XML file: {file}")

    passed = sum(v["passed"] for v in test_summary.values())
    failed = sum(v["failed"] for v in test_summary.values())
    errors = sum(v["errors"] for v in test_summary.values())

    print("\n==== TEST SUMMARY ====")
    print(f"Total tests run: {total_tests}")
    print(f"Passed: {passed}")
    print(f"Failures: {failed}")
    print(f"Errors: {errors}")

    # Detect potentially flaky tests
    flaky_tests = [name for name, results in test_summary.items()
                   if results["passed"] > 0 and (results["failed"] > 0 or results["errors"] > 0)]

    if flaky_tests:
        print("\nPotentially flaky tests:")
        for t in flaky_tests:
            print(f"- {t}")
    else:
        print("\nNo flaky tests detected.")

if __name__ == "__main__":
    analyze_results()