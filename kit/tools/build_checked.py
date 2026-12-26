#!/usr/bin/env python3
# Store source-build entry point. Production build requires the real SDK supplied by the Store.
from pathlib import Path
import sys, subprocess
root=Path(__file__).resolve().parents[2]
sdk=root/"oap-sdk"
for name in ("index.js","package.json"):
 p=sdk/name
 if not p.is_file(): sys.exit("Real Store-provided OAP SDK required; not a standalone installer")
 if b"BENCH_STUB" in p.read_bytes(): sys.exit("Refusing bench SDK in Store packaging")
if sys.argv[1:] != ["rb_hud_bench"]: sys.exit("Unexpected application ID")
subprocess.check_call([sys.executable,str(root/"kit/tools/build.py"),"rb_hud_bench"],cwd=str(root))
