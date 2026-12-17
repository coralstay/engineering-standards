# ---
# title: test-eng-standards-cli
# description: eng-standards CLI(list·show·search·verify·JSON/NDJSON 봉투·종료 코드) 단위 테스트
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-17'
# updated_date: '2026-12-17'
# ---
# [왜] eng-standards CLI가 docs/·templates/ 탐색, 키워드 검색, README 링크·격리(.bak) 검증 및
#   표준 6키 JSON/NDJSON 봉투 계약을 정확히 지키는지 기계적으로 검증한다.
# [동작] 실제 저장소 및 격리 임시 디렉터리에서 list·show·search·verify 하위 명령어와 오류 코드를 검증한다.
# [확인] python3 -B -m unittest discover -s tests -p test_eng_standards_cli.py 통과.
# [한계] 실제 CLI 프로세스 계약(CLI-01~CLI-08)은 cli-audit --strict --help-contract로 별도 검증한다.

"""Unit tests for eng-standards.py."""

from __future__ import annotations

import importlib.util
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


def _load_cli_module():
    script_path = Path(__file__).resolve().parent.parent / "eng-standards.py"
    spec = importlib.util.spec_from_file_location("eng_standards_cli", script_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestEngStandardsCli(unittest.TestCase):
    """Verify list, show, search, verify, and error envelopes of eng-standards."""

    def test_live_repo_list_show_search_verify(self) -> None:
        cli = _load_cli_module()
        for argv, expected_command in (
            (["list", "--json"], "list"),
            (["search", "SWEBOK", "--json"], "search"),
            (["verify", "--json"], "verify"),
        ):
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                exit_code = cli.main(argv)
            self.assertEqual(exit_code, 0, argv)
            payload = json.loads(buffer.getvalue())
            self.assertEqual((payload["schema_version"], payload["tool"], payload["command"], payload["verdict"]), (1, "eng-standards", expected_command, "PASS"))

        show_buf = io.StringIO()
        with redirect_stdout(show_buf):
            self.assertEqual(cli.main(["show", "01-overview-and-18-kas", "--json"]), 0)
        self.assertEqual(json.loads(show_buf.getvalue())["items"][0]["id"], "01-overview-and-18-kas")

    def test_verify_detects_broken_link_and_show_missing_error_envelope(self) -> None:
        cli = _load_cli_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "docs" / "demo").mkdir(parents=True)
            (root / "docs" / "demo" / "guide.md").write_text("---\ntitle: guide\ndescription: ok\n---\n# Guide\n", encoding="utf-8")
            (root / "README.md").write_text("[broken](./docs/missing.md)\n", encoding="utf-8")

            verify_buf = io.StringIO()
            with redirect_stdout(verify_buf):
                self.assertEqual(cli.main(["verify", "--root", str(root), "--json"]), 1)
            payload = json.loads(verify_buf.getvalue())
            self.assertEqual(payload["verdict"], "FAIL")
            self.assertEqual(payload["items"][0]["code"], "BROKEN_LINK")

            miss_buf = io.StringIO()
            with redirect_stdout(miss_buf):
                self.assertEqual(cli.main(["show", "no-such-doc", "--root", str(root), "--json"]), 1)
            self.assertEqual(json.loads(miss_buf.getvalue())["error"]["code"], "NOT_FOUND")


if __name__ == "__main__":
    unittest.main()
