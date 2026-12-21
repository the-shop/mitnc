#!/usr/bin/env bash
# Apply the MIT + NO CLAUDE License (MITNC-1.0) to a repository.
#
#   scripts/apply-mitnc.sh [--force] [--year YYYY] "Copyright Holder" [target-dir]
#
# Writes <target-dir>/LICENSE (default: current directory) with your copyright
# line, then reports package manifests whose license fields need updating.
# Uses the LICENSE next to this script when present, otherwise downloads it.
set -euo pipefail

LICENSE_URL=${MITNC_LICENSE_URL:-https://raw.githubusercontent.com/the-shop/mitnc/main/LICENSE}

die()   { printf 'error: %s\n' "$*" >&2; exit 1; }
usage() { sed -n '4,8p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-2}"; }

force=0
year=$(date +%Y)
args=()
while [ $# -gt 0 ]; do
  case "$1" in
    -f|--force) force=1 ;;
    -y|--year)  [ $# -ge 2 ] || die "--year needs a value"; year=$2; shift ;;
    -h|--help)  usage 0 ;;
    --)         shift; args+=("$@"); break ;;
    -*)         die "unknown option: $1" ;;
    *)          args+=("$1") ;;
  esac
  shift
done
[ ${#args[@]} -ge 1 ] && [ ${#args[@]} -le 2 ] || usage
holder=${args[0]}
target=${args[1]:-.}

[ -n "${holder// }" ]           || die "copyright holder must not be empty"
case "$year" in [0-9][0-9][0-9][0-9]|[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]) ;; *) die "bad year: $year" ;; esac
[ -d "$target" ]                 || die "target directory not found: $target"
if [ -e "$target/LICENSE" ] && [ "$force" -ne 1 ]; then
  die "$target/LICENSE already exists (use --force to replace it)"
fi

tmp=$(mktemp)
trap 'rm -f "$tmp" "$tmp.out"' EXIT

# Piped from curl, BASH_SOURCE[0] is empty or not a file: always download then.
script_dir=
if [ -f "${BASH_SOURCE[0]:-}" ]; then
  script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
fi
if [ -n "$script_dir" ] && [ -f "$script_dir/../LICENSE" ] && grep -q 'MITNC-1.0' "$script_dir/../LICENSE"; then
  cp "$script_dir/../LICENSE" "$tmp"
else
  command -v curl >/dev/null || die "curl is required to download the license"
  curl -fsSL "$LICENSE_URL" -o "$tmp" || die "download failed: $LICENSE_URL"
fi

# Sanity-check the template before writing anything.
grep -q 'NO CLAUDE EXCLUSION' "$tmp" || die "license template looks wrong (Section 2 missing)"
grep -q '^Copyright (c) '     "$tmp" || die "license template has no copyright line"

# ENVIRON avoids awk's backslash processing of -v values.
MITNC_LINE="Copyright (c) $year $holder" awk '
  !done && /^Copyright \(c\) / { print ENVIRON["MITNC_LINE"]; done = 1; next }
  { print }
' "$tmp" > "$tmp.out"

chmod 644 "$tmp.out"
mv "$tmp.out" "$target/LICENSE"
echo "wrote $target/LICENSE  (Copyright (c) $year $holder)"

# Report manifests that still need their license metadata changed.
notes=()
if [ -f "$target/package.json" ] && ! grep -q '"license": *"SEE LICENSE IN LICENSE"' "$target/package.json"; then
  notes+=('package.json   -> "license": "SEE LICENSE IN LICENSE"')
fi
if [ -f "$target/Cargo.toml" ] && ! grep -q '^license-file *= *"LICENSE"' "$target/Cargo.toml"; then
  notes+=('Cargo.toml     -> license-file = "LICENSE"  (and remove any license = "...")')
fi
if [ -f "$target/pyproject.toml" ] && ! grep -q 'LicenseRef-MITNC-1.0' "$target/pyproject.toml"; then
  notes+=('pyproject.toml -> license = "LicenseRef-MITNC-1.0" + license-files = ["LICENSE"]')
fi
if [ ${#notes[@]} -gt 0 ]; then
  echo
  echo "update package metadata:"
  printf '  %s\n' "${notes[@]}"
fi
