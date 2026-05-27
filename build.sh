#!/usr/bin/env bash
set -euo pipefail

echo "=== Starting build.sh ==="

# Show each command (great for debugging)
set -x

python manage.py collectstatic --no-input
python manage.py migrate
echo "from django.contrib.auth import get_user_model; import os; User = get_user_model(); username = os.environ.get('DJANGO_SUPERUSER_USERNAME'); email = os.environ.get('DJANGO_SUPERUSER_EMAIL'); password = os.environ.get('DJANGO_SUPERUSER_PASSWORD'); User.objects.filter(username=username).exists() or User.objects.create_superuser(username, email, password) if username and password else None" | python manage.py shell

set +x
echo "=== Build finished successfully ==="
