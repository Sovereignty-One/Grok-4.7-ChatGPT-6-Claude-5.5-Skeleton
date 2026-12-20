#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENDOR="$ROOT/.vendor/liboqs"
BUILD_ROOT="/tmp/sovereignty-liboqs-0.16.0"
SRC="$BUILD_ROOT/liboqs"
command -v git >/dev/null || { echo "git is required" >&2; exit 1; }
command -v cmake >/dev/null || { echo "cmake is required" >&2; exit 1; }
command -v cc >/dev/null || command -v clang >/dev/null || { echo "C compiler is required" >&2; exit 1; }
command -v python3 >/dev/null || { echo "python3 is required" >&2; exit 1; }
mkdir -p "$BUILD_ROOT" "$ROOT/.vendor"
if [ ! -d "$SRC/.git" ]; then git clone --depth 1 --branch 0.16.0 https://github.com/open-quantum-safe/liboqs.git "$SRC"; fi
cmake -S "$SRC" -B "$BUILD_ROOT/build" -DCMAKE_INSTALL_PREFIX="$VENDOR" -DOQS_ALGS_ENABLED=STD -DOQS_BUILD_ONLY_LIB=ON -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build "$BUILD_ROOT/build" --parallel
cmake --install "$BUILD_ROOT/build"
python3 -m pip install --upgrade "liboqs-python==0.16.0"
export OQS_INSTALL_PATH="$VENDOR"
export LD_LIBRARY_PATH="$VENDOR/lib:$VENDOR/lib64"
export DYLD_LIBRARY_PATH="$VENDOR/lib:$VENDOR/lib64"
export PYTHONPATH="$ROOT"
python3 - <<'PY'
import oqs
name="SLH_DSA_PURE_SHA2_256F"
enabled=oqs.get_enabled_sig_mechanisms()
if name not in enabled: raise SystemExit(f"FAIL: {name} is not enabled; runtime exposes no FIPS 205 SLH-DSA-256f")
print("FIPS 205 runtime available:",name)
print("Enabled signature mechanisms:",len(enabled))
PY
cat <<EOF
liboqs and liboqs-python installed.
For a new shell, export OQS_INSTALL_PATH="$VENDOR" and include "$VENDOR/lib" in LD_LIBRARY_PATH.
EOF
