#!/usr/bin/env bash
# Tests for scripts/apply-mitnc.sh. Run: bash tests/test-apply.sh
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
apply="$root/scripts/apply-mitnc.sh"
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
fail=0
check() { if eval "$2"; then echo "ok   $1"; else echo "FAIL $1"; fail=1; fi; }

d="$work/basic"; mkdir "$d"
holder='Jane & Co. \1 \\ "Q" /|'   # characters that break naive sed/awk -v
bash "$apply" --year 2027 "$holder" "$d" >/dev/null
expected="Copyright (c) 2027 $holder"
check "copyright line replaced"     'grep -qxF -- "$expected" "$d/LICENSE"'
check "template holder gone"        "! grep -q 'The Shop' '$d/LICENSE'"
check "section 2 kept"              "grep -q 'NO CLAUDE EXCLUSION' '$d/LICENSE'"
check "rest of file unchanged"      "diff <(sed 1,4d '$root/LICENSE') <(sed 1,4d '$d/LICENSE') >/dev/null"

check "refuses to overwrite"        "! bash '$apply' X '$d' 2>/dev/null"
bash "$apply" --force --year 2028 'New Holder' "$d" >/dev/null
check "--force overwrites"          "grep -qxF 'Copyright (c) 2028 New Holder' '$d/LICENSE'"

check "rejects bad year"            "! bash '$apply' --year 20x6 X '$work' 2>/dev/null"
check "rejects missing dir"         "! bash '$apply' X '$work/nope' 2>/dev/null"
check "rejects empty holder"        "! bash '$apply' '  ' '$work' 2>/dev/null"

d="$work/meta"; mkdir "$d"; echo '{"license": "MIT"}' > "$d/package.json"; printf 'license = "MIT"\n' > "$d/Cargo.toml"
out=$(bash "$apply" X "$d")
check "flags package.json"          "grep -q 'package.json' <<<\"\$out\""
check "flags Cargo.toml"            "grep -q 'Cargo.toml' <<<\"\$out\""

exit $fail
