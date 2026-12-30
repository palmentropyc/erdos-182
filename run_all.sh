#!/bin/sh
set -eu

echo "=== Running primary verification (verify_all.py) ==="
python3 verify_all.py

echo ""
echo "=== Running independent verification (verify_independent.py) ==="
python3 verify_independent.py

echo ""
echo "=== All verification checks passed ==="
