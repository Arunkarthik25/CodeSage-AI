from scanner import scan_file
from ai_explainer import explain_finding

print("=" * 50)
print("             CODESAGE AI")
print("       AI-POWERED CODE ANALYZER")
print("=" * 50)

filename = input("\nEnter Python filename to scan: ")

print("\nScanning your code...")

results, risk_score, analysis = scan_file(filename)

high_count = sum(1 for item in results if item["severity"] == "HIGH")
error_count = sum(1 for item in results if item["severity"] == "ERROR")
low_count = sum(1 for item in results if item["severity"] == "LOW")

print("\n========== SECURITY REPORT ==========")

if results:
    for item in results:
        print("\nIssue:", item["issue"])
        print("Line:", item.get("line", "N/A"))
        print("Severity:", item["severity"])
        print("Suggestion:", item["suggestion"])

        print("\n========== AI EXPLANATION ==========")

        explanation = explain_finding(item["issue"])
        print(explanation)

        print("\n" + "-" * 50)

else:
    print("No suspicious patterns detected.")

print("\n========== SECURITY SUMMARY ==========")
print("Total Issues:", len(results))
print("High Risk Issues:", high_count)
print("Low Risk Issues:", low_count)
print("Errors:", error_count)

print("Security Risk Score:", risk_score, "/100")

if risk_score >= 75:
    print("Risk Level: HIGH")
elif risk_score >= 40:
    print("Risk Level: MEDIUM")
else:
    print("Risk Level: LOW")

print("\n========== CODE ANALYSIS ==========")
print("Functions Found:", analysis["function_count"])
print("Code Complexity:", analysis["complexity"])
print("Duplicate Lines:", analysis["duplicate_lines"])

print("\n========== SCAN COMPLETED ==========")