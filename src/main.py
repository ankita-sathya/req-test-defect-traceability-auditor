import json

def audit_coverage(requirements: list, scripts: list, bugs: list) -> dict:
    """Audit coverage of requirements by scripts and bugs."""
    covered_by_scripts = {req: "covered" if req in scripts else "uncovered" for req in requirements}
    covered_by_bugs = {req: "covered" if req in bugs else "uncovered" for req in requirements}
    return {req: f"{covered_by_scripts[req]} and {covered_by_bugs[req]}" for req in requirements}

def demo() -> dict:
    """Run the audit_coverage function on small sample data."""
    requirements = ["req1", "req2", "req3"]
    scripts = ["req1", "req3"]
    bugs = ["req2"]
    return audit_coverage(requirements, scripts, bugs)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
