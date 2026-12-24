#!/system/bin/sh
# Read-only diagnostic. No deletion, no changes to application data.
set -eu
ROOT=/sdcard/Android/data/com.xiaomi.aiservice/files/download/taiyi
[ -d "$ROOT" ] || { echo "Taiyi directory unavailable" >&2; exit 1; }
echo "=== DEVICE ==="
getprop ro.product.model
getprop ro.build.version.incremental
echo "=== STORAGE (KiB) ==="
du -k -d 3 "$ROOT" | sort -nr
echo "=== SHA-256 ==="
find "$ROOT" -type f \( -name '*.model' -o -name '*.taiyi' \) -exec sha256sum {} +
