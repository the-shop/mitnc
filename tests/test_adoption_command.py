"""Offline regression tests for README step 1's LICENSE adoption command.

The tests extract the single bash block from README step 1, run it verbatim,
and feed the copyright holder through stdin the same way a user would type it.
A local ``curl`` stub shadows the real command, so no network access occurs.
"""

from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"
LICENSE_PATH = ROOT / "LICENSE"

PINNED_COMMIT = "c60939f0d38bcd3368c16680de33d2cf96adb87a"
PINNED_URL = (
    "https://raw.githubusercontent.com/the-shop/mitnc/"
    + PINNED_COMMIT
    + "/LICENSE"
)
UPSTREAM_NOTICE = b"Copyright (c) 2026 The Shop"
SPDX_IDENTIFIER = b"SPDX-License-Identifier: LicenseRef-MITNC-1.0"

BASH = shutil.which("bash") or "/bin/bash"
HOLDER_PROMPT = "Copyright holder: "

CURL_STUB = r"""#!/bin/sh
# Local curl stub used by the tests. It never touches the network.
out=""
want_out=0
for arg in "$@"; do
  if [ "$want_out" -eq 1 ]; then
    out=$arg
    want_out=0
    continue
  fi
  if [ "$arg" = "-o" ]; then
    want_out=1
  fi
done
if [ -z "$out" ]; then
  echo "curl stub: missing -o argument" >&2
  exit 2
fi
printf '%s\n' "$*" >> "$MITNC_TEST_CURL_LOG"
mode=${MITNC_TEST_CURL_MODE:-success}
case "$mode" in
  fail)
    echo "curl stub: simulated download failure" >&2
    exit 22
    ;;
  race)
    cp "$MITNC_TEST_CURL_FIXTURE" "$out" || exit 3
    printf '%s\n' "${MITNC_TEST_RACE_CONTENT:-created during download}" > LICENSE
    ;;
  *)
    cp "$MITNC_TEST_CURL_FIXTURE" "$out" || exit 3
    ;;
esac
exit 0
"""


def read_step_one_section():
    """Return the README text between the step 1 and step 2 headings."""
    text = README_PATH.read_text(encoding="utf-8")
    heading = "### 1. Add `LICENSE`"
    if heading not in text:
        raise AssertionError("README is missing the step 1 heading: %r" % heading)
    start = text.index(heading) + len(heading)
    end = text.index("### 2.", start)
    return text[start:end]


def extract_bash_block():
    """Return the contents of README step 1's single bash code block."""
    lines = read_step_one_section().splitlines()
    fences = [index for index, line in enumerate(lines) if line.startswith("```")]
    if len(fences) != 2:
        raise AssertionError(
            "README step 1 must contain exactly one fenced block; "
            "found %d fence lines" % len(fences)
        )
    opening, closing = fences
    if lines[opening].strip() != "```bash":
        raise AssertionError(
            "README step 1 block is not a bash block: %r" % lines[opening]
        )
    return "\n".join(lines[opening + 1 : closing]) + "\n"


class AdoptionCommandTests(unittest.TestCase):
    def setUp(self):
        self._tempdir = tempfile.TemporaryDirectory(prefix="mitnc-adoption-")
        self.addCleanup(self._tempdir.cleanup)
        self.workdir = Path(self._tempdir.name)

        self._repo_number = 0
        self.repo = self.new_repo()

        self.bin_dir = self.workdir / "bin"
        self.bin_dir.mkdir()
        curl_stub = self.bin_dir / "curl"
        curl_stub.write_text(CURL_STUB, encoding="utf-8")
        curl_stub.chmod(0o755)

        self.license_bytes = LICENSE_PATH.read_bytes()
        self.fixture_path = self.workdir / "fixture.LICENSE"
        self.fixture_path.write_bytes(self.license_bytes)
        self.curl_log = self.workdir / "curl.log"

        self.snippet = extract_bash_block()
        self.snippet_path = self.workdir / "install-license.sh"
        self.snippet_path.write_text(self.snippet, encoding="utf-8")

    def new_repo(self):
        self._repo_number += 1
        repo = self.workdir / ("repo%d" % self._repo_number)
        repo.mkdir()
        return repo

    def child_env(self, curl_mode="success"):
        env = os.environ.copy()
        for name in ("BASH_ENV", "ENV", "CDPATH"):
            env.pop(name, None)
        env["PATH"] = str(self.bin_dir) + os.pathsep + (env.get("PATH") or os.defpath)
        env.update(
            {
                "LC_ALL": "C",
                "LANG": "C",
                "PYTHONUTF8": "0",
                "PYTHONCOERCECLOCALE": "0",
                "MITNC_TEST_CURL_FIXTURE": str(self.fixture_path),
                "MITNC_TEST_CURL_MODE": curl_mode,
                "MITNC_TEST_CURL_LOG": str(self.curl_log),
            }
        )
        return env

    def run_snippet(self, stdin_bytes, curl_mode="success", extra_env=None):
        env = self.child_env(curl_mode)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            [BASH, str(self.snippet_path)],
            cwd=str(self.repo),
            env=env,
            input=stdin_bytes,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=60,
        )

    def run_with_holder(self, holder, curl_mode="success", extra_env=None):
        return self.run_snippet(
            (holder + "\n").encode("utf-8"), curl_mode, extra_env
        )

    def output_for_message(self, result):
        return "\nstdout: %s\nstderr: %s" % (
            result.stdout.decode("utf-8", "replace"),
            result.stderr.decode("utf-8", "replace"),
        )

    def assert_success(self, result):
        self.assertEqual(
            result.returncode, 0, "snippet failed" + self.output_for_message(result)
        )
        self.assertNotIn(b"Traceback (most recent call last)", result.stderr)

    def assert_clean_rejection(self, result):
        self.assertNotEqual(
            result.returncode,
            0,
            "snippet unexpectedly succeeded" + self.output_for_message(result),
        )
        self.assertEqual(sorted(path.name for path in self.repo.iterdir()), [])
        self.assertNotIn(b"Traceback (most recent call last)", result.stderr)

    def expected_license(self, holder):
        template = self.fixture_path.read_bytes()
        self.assertEqual(template.count(UPSTREAM_NOTICE), 1)
        return template.replace(
            UPSTREAM_NOTICE,
            ("Copyright (c) 2026 " + holder).encode("utf-8"),
            1,
        )

    def assert_installed(self, holder, result):
        self.assert_success(result)
        self.assertEqual(sorted(path.name for path in self.repo.iterdir()), ["LICENSE"])
        license_path = self.repo / "LICENSE"
        self.assertTrue(license_path.is_file())
        self.assertFalse(license_path.is_symlink())
        data = license_path.read_bytes()
        self.assertEqual(data, self.expected_license(holder))
        self.assertEqual(stat.S_IMODE(license_path.stat().st_mode), 0o644)

        template_lines = self.fixture_path.read_bytes().splitlines(keepends=True)
        installed_lines = data.splitlines(keepends=True)
        self.assertEqual(len(template_lines), len(installed_lines))
        changed = [
            index
            for index, (before, after) in enumerate(
                zip(template_lines, installed_lines)
            )
            if before != after
        ]
        notice_line = next(
            index
            for index, line in enumerate(template_lines)
            if UPSTREAM_NOTICE in line
        )
        self.assertEqual(changed, [notice_line])

    def test_readme_step_1_has_exactly_one_bash_block(self):
        section = read_step_one_section()
        self.assertEqual(section.count("```bash"), 1)
        fences = [line for line in section.splitlines() if line.startswith("```")]
        self.assertEqual(fences, ["```bash", "```"])
        self.assertTrue(extract_bash_block().strip())

    def test_readme_states_prerequisites_and_scope(self):
        section = read_step_one_section().lower()
        self.assertIn("requires bash, curl, and python 3", section)
        self.assertIn("utf-8", section)
        for phrase in ("macos", "bash 3.2", "python 3.9"):
            self.assertIn(phrase, section)
        self.assertIn("native windows", section)
        self.assertIn("not supported", section)
        self.assertIn("linux", section)
        self.assertIn("git bash", section)
        self.assertIn("have not been tested", section)

    def test_snippet_download_url_is_the_pinned_commit(self):
        urls = re.findall(r"https?://\S+", self.snippet)
        self.assertEqual(urls, [PINNED_URL])
        self.assertRegex(PINNED_COMMIT, r"^[0-9a-f]{40}$")
        self.assertNotIn("/main/", self.snippet)

    def test_snippet_sends_the_raw_holder_over_fd_3(self):
        self.assertIn('3<<<"$holder"', self.snippet)
        self.assertIn('os.fdopen(3, "rb").read().decode("utf-8")', self.snippet)
        self.assertIn("IFS= read -r holder", self.snippet)
        self.assertEqual(self.snippet.count('"$holder"'), 1)
        self.assertNotIn("argv[2]", self.snippet)

    def test_snippet_keeps_fail_safe_shell_anchors(self):
        for anchor in (
            "[ -e LICENSE ] || [ -L LICENSE ]",
            "mktemp ./.mitnc-license.XXXXXX",
            "trap 'rm -f \"$tmp\"' EXIT",
            "curl -fsSL " + PINNED_URL + ' -o "$tmp"',
            'chmod 644 "$tmp"',
            'if ! ln "$tmp" LICENSE; then',
            "trap - EXIT",
        ):
            self.assertIn(anchor, self.snippet)

    def test_snippet_passes_bash_syntax_check(self):
        check = subprocess.run(
            [BASH, "-n", str(self.snippet_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.assertEqual(
            check.returncode, 0, check.stderr.decode("utf-8", "replace")
        )

    def test_subprocess_environment_is_not_utf8_mode(self):
        probe = subprocess.run(
            [
                "python3",
                "-c",
                "import locale, sys; print(sys.flags.utf8_mode); "
                "print(locale.getpreferredencoding(False))",
            ],
            cwd=str(self.repo),
            env=self.child_env(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.assertEqual(
            probe.returncode, 0, probe.stderr.decode("utf-8", "replace")
        )
        lines = probe.stdout.decode("utf-8", "replace").splitlines()
        self.assertEqual(lines[0], "0")
        self.assertNotIn("utf-8", lines[1].lower())
        self.assertNotIn("utf8", lines[1].lower())

    def test_installs_unicode_holder_with_shell_metacharacters(self):
        holder = "Zoë \"Ray\" O'Neil $HOME `touch INJECTED` $(touch INJECTED) \\ end"
        result = self.run_with_holder(holder)
        self.assert_installed(holder, result)
        self.assertIn(HOLDER_PROMPT, result.stdout.decode("utf-8", "replace"))
        self.assertFalse((self.repo / "INJECTED").exists())
        self.assertFalse(any("INJECTED" in path.name for path in self.repo.rglob("*")))

    def test_plain_space_and_apostrophe_holders(self):
        for holder in ("Alice", "Ada Lovelace", "O'Neil"):
            with self.subTest(holder=holder):
                self.repo = self.new_repo()
                self.assert_installed(holder, self.run_with_holder(holder))

    def test_holder_whitespace_is_trimmed(self):
        result = self.run_with_holder("  Ada Lovelace\t")
        self.assert_installed("Ada Lovelace", result)

    def test_existing_license_is_rejected_and_unchanged(self):
        license_path = self.repo / "LICENSE"
        original = b"existing license\n"
        license_path.write_bytes(original)
        license_path.chmod(0o600)
        original_inode = license_path.stat().st_ino

        result = self.run_with_holder("Alice")

        self.assertNotEqual(
            result.returncode, 0, self.output_for_message(result)
        )
        self.assertEqual(license_path.read_bytes(), original)
        self.assertEqual(stat.S_IMODE(license_path.stat().st_mode), 0o600)
        self.assertEqual(license_path.stat().st_ino, original_inode)
        self.assertEqual(sorted(path.name for path in self.repo.iterdir()), ["LICENSE"])
        self.assertFalse(
            self.curl_log.exists(), "curl must not run when LICENSE already exists"
        )
        self.assertNotIn(b"Copyright holder:", result.stdout)

    def test_dangling_symlink_is_rejected_and_unchanged(self):
        license_path = self.repo / "LICENSE"
        os.symlink("missing-target", str(license_path))

        result = self.run_with_holder("Alice")

        self.assertNotEqual(
            result.returncode, 0, self.output_for_message(result)
        )
        self.assertTrue(license_path.is_symlink())
        self.assertEqual(os.readlink(str(license_path)), "missing-target")
        self.assertFalse((self.repo / "missing-target").exists())
        self.assertEqual(sorted(path.name for path in self.repo.iterdir()), ["LICENSE"])
        self.assertFalse(self.curl_log.exists())
        self.assertNotIn(b"Copyright holder:", result.stdout)

    def test_license_created_during_download_is_not_overwritten(self):
        sentinel = b"created during download\n"
        result = self.run_with_holder(
            "Alice",
            curl_mode="race",
            extra_env={
                "MITNC_TEST_RACE_CONTENT": sentinel.decode("ascii").rstrip("\n")
            },
        )

        self.assertNotEqual(
            result.returncode, 0, self.output_for_message(result)
        )
        self.assertEqual((self.repo / "LICENSE").read_bytes(), sentinel)
        self.assertEqual(sorted(path.name for path in self.repo.iterdir()), ["LICENSE"])
        self.assertIn(b"no existing file was replaced", result.stderr)
        self.assertTrue(self.curl_log.exists())

    def test_missing_copyright_line_is_rejected(self):
        fixture = self.license_bytes.replace(UPSTREAM_NOTICE, b"")
        self.assertNotIn(UPSTREAM_NOTICE, fixture)
        self.fixture_path.write_bytes(fixture)

        result = self.run_with_holder("Alice")

        self.assert_clean_rejection(result)
        self.assertIn(b"copyright", result.stderr.lower())

    def test_duplicate_copyright_line_is_rejected(self):
        fixture = self.license_bytes + b"\n" + UPSTREAM_NOTICE + b"\n"
        self.assertEqual(fixture.count(UPSTREAM_NOTICE), 2)
        self.fixture_path.write_bytes(fixture)

        result = self.run_with_holder("Alice")

        self.assert_clean_rejection(result)
        self.assertIn(b"exactly one", result.stderr)

    def test_missing_spdx_identifier_is_rejected(self):
        fixture = self.license_bytes.replace(
            SPDX_IDENTIFIER, b"SPDX-License-Identifier: MIT"
        )
        self.assertNotIn(SPDX_IDENTIFIER, fixture)
        self.fixture_path.write_bytes(fixture)

        result = self.run_with_holder("Alice")

        self.assert_clean_rejection(result)
        self.assertIn(b"not MITNC-1.0", result.stderr)

    def test_download_failure_cleans_up_the_temp_file(self):
        result = self.run_with_holder("Alice", curl_mode="fail")

        self.assert_clean_rejection(result)
        self.assertIn(b"simulated download failure", result.stderr)
        self.assertTrue(self.curl_log.exists())

    def test_empty_and_whitespace_holders_are_rejected(self):
        cases = (
            ("empty line", b"\n"),
            ("whitespace only", b"   \t \n"),
            ("no input (EOF)", b""),
        )
        for label, stdin_bytes in cases:
            with self.subTest(label=label):
                self.repo = self.new_repo()
                result = self.run_snippet(stdin_bytes)
                self.assert_clean_rejection(result)

    def test_placeholder_holder_is_rejected(self):
        for stdin_bytes in (b"YOUR NAME\n", b"  YOUR NAME  \n"):
            with self.subTest(stdin=stdin_bytes):
                self.repo = self.new_repo()
                result = self.run_snippet(stdin_bytes)
                self.assert_clean_rejection(result)
                self.assertIn(b"YOUR NAME", result.stderr)

    def test_carriage_return_in_holder_is_rejected(self):
        for stdin_bytes in (b"Alice\r\n", b"A\rB\n"):
            with self.subTest(stdin=stdin_bytes):
                self.repo = self.new_repo()
                result = self.run_snippet(stdin_bytes)
                self.assert_clean_rejection(result)

    def test_invalid_utf8_holder_is_rejected(self):
        result = self.run_snippet(b"\xff\n")

        self.assert_clean_rejection(result)
        self.assertIn(b"UTF-8", result.stderr)

    def test_crlf_line_endings_are_preserved(self):
        crlf = self.license_bytes.replace(b"\n", b"\r\n")
        self.fixture_path.write_bytes(crlf)

        result = self.run_with_holder("Alice")

        self.assert_installed("Alice", result)
        self.assertIn(b"\r\n", (self.repo / "LICENSE").read_bytes())


if __name__ == "__main__":
    unittest.main()
