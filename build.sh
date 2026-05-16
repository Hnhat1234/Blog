#!/usr/bin/env bash
set -euo pipefail

echo "=== Starting build.sh ==="

# Show each command (great for debugging)
set -x

python manage.py collectstatic --no-input
python manage.py migrate

set +x
echo "=== Build finished successfully ==="
