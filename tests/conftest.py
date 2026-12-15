"""Write a CSV summary of pytest outcomes after each test session."""
from pathlib import Path
import csv

def pytest_terminal_summary(terminalreporter, exitstatus, config):
    root = Path(config.rootpath)
    output = root / "reports" / "test_results.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for outcome in ("passed", "failed", "skipped", "error"):
        for report in terminalreporter.stats.get(outcome, []):
            rows.append({
                "test": getattr(report, "nodeid", "session"),
                "result": outcome.upper(),
                "duration_seconds": round(getattr(report, "duration", 0.0), 4),
            })
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["test", "result", "duration_seconds"])
        writer.writeheader()
        writer.writerows(rows)
    terminalreporter.write_line(f"Test summary saved to {output.relative_to(root)} (exit code {exitstatus})")
