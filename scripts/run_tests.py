from __future__ import annotations

import base64
import gzip
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
TEST_DIR = ROOT / "tests"
BUNDLE = DATA_DIR / "dataset_bundle.json.gz.b64"
COMPRESSED_TESTS = TEST_DIR / "test_engine.py.gz.b64"
GENERATED_TEST = TEST_DIR / "test_engine.py"


def main() -> int:
    """Expand the compressed original test module and its synthetic JSON fixtures, run pytest, clean up."""
    if not BUNDLE.exists() or not COMPRESSED_TESTS.exists():
        raise SystemExit("Repository bundle is incomplete: missing compressed dataset or test suite.")

    bundle = json.loads(gzip.decompress(base64.b64decode(BUNDLE.read_text(encoding="ascii"))).decode("utf-8"))
    test_source = gzip.decompress(base64.b64decode(COMPRESSED_TESTS.read_text(encoding="ascii")))

    created_data: list[Path] = []
    if GENERATED_TEST.exists():
        raise SystemExit(f"Refusing to overwrite existing {GENERATED_TEST}")

    try:
        for name, rows in bundle.items():
            path = DATA_DIR / f"{name}.json"
            if path.exists():
                continue
            path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            created_data.append(path)

        GENERATED_TEST.write_bytes(test_source)
        command = [sys.executable, "-m", "pytest", "-q", str(GENERATED_TEST)]
        print("Expanding original 55-test suite from the compressed source bundle…", flush=True)
        return subprocess.run(command, cwd=ROOT, check=False).returncode
    finally:
        if GENERATED_TEST.exists():
            GENERATED_TEST.unlink()
        for path in created_data:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
