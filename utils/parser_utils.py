def parse_status(text: str) -> str:
    """Extract STATUS value from reviewer / tester output."""
    for line in text.splitlines():
        if line.strip().upper().startswith("STATUS:"):
            return line.split(":", 1)[1].strip().lower()
    return "unknown"