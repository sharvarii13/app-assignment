"""Experiment 2: Dynamic Report Generator using decorators and magic methods."""
from datetime import datetime
from functools import wraps


def log_report(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Generating report with {func.__name__}...")
        result = func(*args, **kwargs)
        print("Report generated successfully.\n")
        return result
    return wrapper


class Report:
    report_count = 0

    def __init__(self, title, rows):
        self.title = title
        self.rows = rows
        Report.report_count += 1

    @classmethod
    def from_text(cls, title, text):
        """Create a report from newline-separated text."""
        return cls(title, text.splitlines())

    @staticmethod
    def current_date():
        return datetime.now().strftime("%Y-%m-%d")

    @log_report
    def generate(self, style="plain"):
        line = "=" * 45
        if style == "star":
            line = "*" * 45
        body = "\n".join(str(row) for row in self.rows)
        return f"{line}\n{self.title}\nDate: {self.current_date()}\n{line}\n{body}\n{line}"

    def __str__(self):
        return f"Report: {self.title} ({len(self.rows)} rows)"

    def __repr__(self):
        return f"Report(title={self.title!r}, rows={self.rows!r})"


if __name__ == "__main__":
    report = Report.from_text(
        "Student Marks Report",
        "Aarav - 85\nMeera - 91\nKabir - 78"
    )
    print(report)
    print(report.generate(style="star"))
    print("Total reports created:", Report.report_count)
