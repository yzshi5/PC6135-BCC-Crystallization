"""Run all local checks from an arbitrary working directory."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    print("PC-6135 BCC | Local verification only. No Lean verdict.", flush=True)
    for name in ("basis.py", "anchors.py", "cayley_menger.py", "audit.py", "transport.py"):
        print(f"\n--- {name} ---", flush=True)
        subprocess.run([sys.executable, "-I", str(Path(__file__).resolve().with_name(name))],
                       check=True)
    print("\nPASS | Three finite geometry checks and all supplementary checks.")
    print("The analytic proof and the scope of the result require expert review.")

