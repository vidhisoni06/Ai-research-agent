import csv
import json
import re
import sys
import time
from pathlib import Path

from workflow.graph import build_graph

HEADINGS = ["Abstract", "Introduction", "Research Objectives", "Methodology",
            "Main Findings", "Detailed Analysis", "Challenges and Limitations",
            "Conclusion", "References"]

number = int(sys.argv[1])  # which topic to run, 1 to 5
topic = json.loads(Path("tests/test_topics.json").read_text())[number - 1]

start = time.perf_counter()
state = build_graph().invoke({"topic": topic, "errors": []})
seconds = round(time.perf_counter() - start, 1)

report = state.get("report", "")
findings = state.get("checked", {}).get("findings", [])
body, _, references = report.partition("## References")
cited = set(re.findall(r"\[(S\d+)\]", body))
listed = set(re.findall(r"\[(S\d+)\]", references))

row = {"topic": topic, "success": bool(report), "seconds": seconds,
       "web": len(state.get("web_sources", [])),
       "papers": len(state.get("academic_sources", [])),
       "claims": len(findings),
       "supported": sum(f["status"] == "supported" for f in findings),
       "sections_found": sum(f"## {h}" in report for h in HEADINGS),
       "missing_references": len(cited - listed),
       "errors": len(state.get("errors", []))}

Path("tests/results").mkdir(exist_ok=True)
Path(f"tests/results/report_{number}.md").write_text(report, encoding="utf-8")

csv_path = Path("tests/results/results.csv")
is_new = not csv_path.exists()
with csv_path.open("a", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=row.keys())
    if is_new:
        writer.writeheader()
    writer.writerow(row)

print(row)
print("Errors:", state.get("errors", []))