from pathlib import Path
import sys

def load_sample(sample_dir: str) -> dict:
    sample_path = Path(sample_dir)

    requirement_path = sample_path / "requirement.md"
    diff_path = sample_path / "change.diff"
    design_path = sample_path / "design.md"

    requirement = requirement_path.read_text(encoding="utf-8")
    diff = diff_path.read_text(encoding="utf-8")
    if design_path.exists():
        design = design_path.read_text(encoding="utf-8")
    else:
        design = ""

    return {
        "requirement": requirement,
        "diff": diff,
        "design": design,
    }

if __name__ == "__main__":
    sample_dir = sys.argv[1]
    sample = load_sample(sample_dir)
    print(sample)