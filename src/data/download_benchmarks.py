"""Download benchmark artifacts used in the TCP study."""

from __future__ import annotations

from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[2] / "data"
RAW_DIR = DATA_DIR / "raw"


def main() -> None:
    """Placeholder entry point for downloading benchmark archives."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Benchmark downloads target directory: {RAW_DIR}")


if __name__ == "__main__":
    main()
