#!/usr/bin/env python3
# ---
# title: eng-standards
# description: SWEBOK V4.0a · PMBOK 8th · ISO 29119 · ISTQB · IEEE 1012 · OWASP ASVS 표준 문서·템플릿 조회·검색·검증 CLI
# authors: [coralstay, ai-antigravity]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-12-17'
# updated_date: '2026-12-17'
# ---
# [왜] engineering-standards 저장소는 3대 공학 표준 요약 문서(docs/)와 템플릿(templates/)을 보관하지만
#   명령줄 인터페이스가 없어 사람과 에이전트가 표준 근거를 검색·검증하거나 타 도구로 파이프 전달할 수 없었다.
#   참고 표준: POSIX.1-2024 §12.2, clig.dev, RFC 8259, JSON Schema 2020-12, AE-01~AE-09.
# [동작] 입력: list·show·search·verify 하위 명령어 및 --format text|json|ndjson·--json·--root 옵션 →
#   처리: docs/·templates/ 마크다운 YAML 머리말·제목·목차 파싱, 키워드 검색, README 내부 링크 및 격리(*.bak) 검증 →
#   출력: 사람용 평문 또는 RFC 8259 6키 JSON/NDJSON 파이프 봉투(종료 코드 0/1/2/130/141).
# [확인] tests/test_eng_standards_cli.py, cli-audit --strict --help-contract --pipe-probe "list --json",
#   arch-fitness.py --strict, ruff check, source-header lint --strict 통과.
# [한계] 읽기 전용 조회·검증 도구이며 raw/ 원서 아카이브 바이너리(PDF 등)는 본문 검색에서 제외한다.

"""Read-only lookup, search, and verification CLI for engineering-standards."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

CLI_VERSION = "1.0.0"
SCHEMA_VERSION = 1
DEFAULT_REPO_ROOT = Path(__file__).resolve().parent
_LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")

_HELP_TEXT = """eng-standards — SWEBOK·PMBOK·ISO 29119·ISTQB·IEEE 1012·OWASP ASVS 표준 문서·템플릿 조회기

Usage:
  eng-standards <command> [options] [arguments...]

Examples:
  eng-standards list --json
  eng-standards search "ISO 29119" --format ndjson | jq -r '.path'
  eng-standards verify --strict --json

Commands:
  list          docs/·templates/ 표준 문서 및 템플릿 목록 조회
  show          특정 표준 문서의 메타정보·목차 개요 상세 조회
  search        표준 문서 제목·목차·본문에서 키워드 검색
  verify        YAML 머리말·README 내부 링크·격리 파일(*.bak) 정합성 검증

Options:
  -h, --help                 표준 6절 도움말을 출력하고 종료
  -V, --version              도구 이름과 버전(SemVer)을 한 줄로 출력
  --format text|json|ndjson  출력 형식 지정 (기본값: text)
  --json                     RFC 8259 JSON 파이프 봉투 출력 (--format json 단축)
  --root PATH                대상 engineering-standards 저장소 경로
  --strict                   verify 시 경고(WARN)도 실패(종료 코드 1)로 판정

Exit Codes:
  0    정상 완료 또는 검증 통과
  1    조회 대상 없음 또는 정합성 위반 검출
  2    알 수 없는 옵션 또는 인자 오류
  130  사용자 인터럽트(SIGINT)
  141  하류 파이프 조기 종료(SIGPIPE)

Environment:
  NO_COLOR   비어 있지 않은 값 설정 시 ANSI 제어문자 출력 금지
"""


def _parse_frontmatter_and_headings(markdown_text: str) -> tuple[dict[str, str], list[str]]:
    lines = markdown_text.splitlines()
    metadata: dict[str, str] = {}
    body_start = 0
    if lines and lines[0].strip() == "---":
        for index, line in enumerate(lines[1:], start=1):
            if line.strip() == "---":
                body_start = index + 1
                break
            if ":" in line:
                key, value = line.split(":", 1)
                metadata[key.strip()] = value.strip().strip("'\"")
    headings: list[str] = []
    in_fence = False
    for line in lines[body_start:]:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and stripped.startswith("#"):
            headings.append(stripped)
    return metadata, headings


def _discover_documents(repo_root: Path, kind: str) -> list[dict[str, Any]]:
    roots: list[tuple[str, Path]] = []
    if kind in ("docs", "all"):
        roots.append(("doc", repo_root / "docs"))
    if kind in ("templates", "all"):
        roots.append(("template", repo_root / "templates"))
    records: list[dict[str, Any]] = []
    for doc_kind, folder in roots:
        if not folder.is_dir():
            continue
        for file_path in sorted(folder.rglob("*.md")):
            if file_path.name.endswith(".bak") or not file_path.is_file():
                continue
            relative = str(file_path.relative_to(repo_root))
            try:
                text = file_path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            metadata, headings = _parse_frontmatter_and_headings(text)
            domain = file_path.parent.name if doc_kind == "doc" else "templates"
            records.append({
                "id": file_path.stem,
                "kind": doc_kind,
                "domain": domain,
                "title": metadata.get("title") or file_path.stem,
                "description": metadata.get("description", ""),
                "path": str(file_path.resolve()),
                "relative_path": relative,
                "heading_count": len(headings),
                "headings": headings[:20],
            })
    records.sort(key=lambda item: (item["kind"], item["relative_path"]))
    return records


def _emit_envelope(command: str, verdict: str, summary: dict[str, Any], items: list[dict[str, Any]], output_format: str) -> None:
    if output_format == "ndjson":
        for item in items:
            record = {"schema_version": SCHEMA_VERSION, "tool": "eng-standards", "command": command, "verdict": verdict, **item}
            print(json.dumps(record, ensure_ascii=False), flush=True)
        return
    payload = {
        "schema_version": SCHEMA_VERSION,
        "tool": "eng-standards",
        "command": command,
        "verdict": verdict,
        "summary": summary,
        "items": items,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def _emit_error(command: str, code: str, message: str, target: str | None, fix: str, output_format: str) -> None:
    if output_format == "json":
        payload = {
            "schema_version": SCHEMA_VERSION,
            "tool": "eng-standards",
            "command": command,
            "verdict": "FAIL",
            "error": {"code": code, "message": message, "target": target, "fix": fix},
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    print(f"eng-standards: error: {message}", file=sys.stderr)


def _run_list(repo_root: Path, kind: str, output_format: str) -> int:
    records = _discover_documents(repo_root, kind)
    slim_items = [{key: value for key, value in item.items() if key != "headings"} for item in records]
    if output_format in ("json", "ndjson"):
        _emit_envelope("list", "PASS", {"count": len(slim_items), "kind": kind}, slim_items, output_format)
        return 0
    for item in slim_items:
        print(f"{item['kind']:<9} {item['domain']:<18} {item['id']:<34} {item['description']}")
    print(f"\nTotal: {len(slim_items)} document(s)")
    return 0


def _run_show(repo_root: Path, query: str, output_format: str) -> int:
    records = _discover_documents(repo_root, "all")
    matches = [item for item in records if query in (item["id"], item["title"], item["relative_path"])]
    if not matches:
        _emit_error("show", "NOT_FOUND", f"Document not found: {query}", query, "Run `eng-standards list` to view available documents.", output_format)
        return 1
    chosen = matches[0]
    if output_format in ("json", "ndjson"):
        _emit_envelope("show", "PASS", {"id": chosen["id"], "headings": chosen["heading_count"]}, [chosen], output_format)
        return 0
    print(f"{chosen['title']} ({chosen['relative_path']})")
    print(f"  Description : {chosen['description']}")
    print(f"  Path        : {chosen['path']}")
    print("  Outline:")
    for heading in chosen["headings"]:
        print(f"    {heading}")
    return 0


def _run_search(repo_root: Path, keyword: str, output_format: str) -> int:
    needle = keyword.strip().lower()
    if not needle:
        print("eng-standards: error: search keyword cannot be empty", file=sys.stderr)
        return 2
    hits: list[dict[str, Any]] = []
    for item in _discover_documents(repo_root, "all"):
        file_path = Path(item["path"])
        try:
            content = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        matched_lines = [
            (line_number, raw_line.strip())
            for line_number, raw_line in enumerate(content.splitlines(), start=1)
            if needle in raw_line.lower()
        ]
        if matched_lines:
            hits.append({
                "id": item["id"],
                "kind": item["kind"],
                "domain": item["domain"],
                "path": item["path"],
                "relative_path": item["relative_path"],
                "match_count": len(matched_lines),
                "sample_line": matched_lines[0][0],
                "sample_text": matched_lines[0][1][:140],
            })
    if output_format in ("json", "ndjson"):
        _emit_envelope("search", "PASS", {"query": keyword, "matches": len(hits)}, hits, output_format)
        return 0
    if not hits:
        print(f"No matches for: {keyword}")
        return 0
    for hit in hits:
        print(f"{hit['relative_path']}:{hit['sample_line']} ({hit['match_count']} hit(s)) — {hit['sample_text']}")
    return 0


def _check_readme_links(repo_root: Path) -> list[dict[str, Any]]:
    readme_path = repo_root / "README.md"
    if not readme_path.is_file():
        return [{"code": "MISSING_README", "severity": "FAIL", "path": str(readme_path), "message": "README.md is missing"}]
    findings: list[dict[str, Any]] = []
    try:
        readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
    except OSError as read_error:
        return [{"code": "UNREADABLE_README", "severity": "FAIL", "path": str(readme_path), "message": f"Cannot read README.md: {read_error}"}]
    for raw_target in _LINK_PATTERN.findall(readme_text):
        if raw_target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (repo_root / raw_target).resolve()
        if raw_target.endswith(".bak"):
            findings.append({"code": "BAK_LINK", "severity": "FAIL", "path": str(readme_path), "message": f"README links quarantined .bak file: {raw_target}"})
        elif not resolved.exists():
            findings.append({"code": "BROKEN_LINK", "severity": "FAIL", "path": str(readme_path), "message": f"Broken README link: {raw_target}"})
    return findings


def _render_verify_output(
    verdict: str,
    summary: dict[str, Any],
    findings: list[dict[str, Any]],
    output_format: str,
) -> None:
    if output_format in ("json", "ndjson"):
        _emit_envelope("verify", verdict, summary, findings, output_format)
        return
    print(f"Verification: {verdict} (documents={summary['documents']}, errors={summary['errors']}, warnings={summary['warnings']})")
    for finding in findings:
        print(f"  [{finding['severity']}] {finding['code']} {finding['path']}: {finding['message']}")


def _run_verify(repo_root: Path, strict: bool, output_format: str) -> int:
    records = _discover_documents(repo_root, "all")
    findings = _check_readme_links(repo_root)
    findings.extend(
        {"code": "MISSING_DESCRIPTION", "severity": "WARN", "path": item["path"], "message": f"Frontmatter description missing in {item['relative_path']}"}
        for item in records
        if not item["description"]
    )
    fail_count = sum(1 for finding in findings if finding["severity"] == "FAIL")
    warn_count = sum(1 for finding in findings if finding["severity"] == "WARN")
    verdict = "FAIL" if fail_count else ("WARN" if warn_count else "PASS")
    summary = {"documents": len(records), "errors": fail_count, "warnings": warn_count}
    _render_verify_output(verdict, summary, findings, output_format)
    return 1 if (verdict == "FAIL" or (strict and verdict == "WARN")) else 0


def _add_shared_options(parser: argparse.ArgumentParser, *, suppress_defaults: bool = False) -> None:
    format_default = argparse.SUPPRESS if suppress_defaults else "text"
    bool_default = argparse.SUPPRESS if suppress_defaults else False
    root_default = argparse.SUPPRESS if suppress_defaults else None
    parser.add_argument("--format", choices=("text", "json", "ndjson"), default=format_default, dest="output_format")
    parser.add_argument("--json", action="store_true", default=bool_default, dest="json_flag")
    parser.add_argument("--root", type=Path, default=root_default)


def build_parser() -> argparse.ArgumentParser:
    """Build POSIX/AE-01/CLI-08 compliant argument parser for eng-standards."""
    parser_kwargs: dict[str, Any] = {"color": False} if sys.version_info >= (3, 14) else {}
    parser = argparse.ArgumentParser(prog="eng-standards", add_help=False, **parser_kwargs)
    parser.add_argument("-h", "--help", action="store_true", dest="show_help")
    parser.add_argument("-V", "--version", action="version", version=f"eng-standards {CLI_VERSION}")
    _add_shared_options(parser, suppress_defaults=False)
    subparsers = parser.add_subparsers(dest="subcommand")

    list_parser = subparsers.add_parser("list", **parser_kwargs)
    list_parser.add_argument("--kind", choices=("docs", "templates", "all"), default="all")
    _add_shared_options(list_parser, suppress_defaults=True)

    show_parser = subparsers.add_parser("show", **parser_kwargs)
    show_parser.add_argument("target")
    _add_shared_options(show_parser, suppress_defaults=True)

    search_parser = subparsers.add_parser("search", **parser_kwargs)
    search_parser.add_argument("query")
    _add_shared_options(search_parser, suppress_defaults=True)

    verify_parser = subparsers.add_parser("verify", **parser_kwargs)
    verify_parser.add_argument("--strict", action="store_true")
    _add_shared_options(verify_parser, suppress_defaults=True)
    return parser


def _dispatch_command(parsed: argparse.Namespace, repo_root: Path, output_format: str) -> int:
    if parsed.subcommand == "list":
        return _run_list(repo_root, parsed.kind, output_format)
    if parsed.subcommand == "show":
        return _run_show(repo_root, parsed.target, output_format)
    if parsed.subcommand == "search":
        return _run_search(repo_root, parsed.query, output_format)
    return _run_verify(repo_root, parsed.strict, output_format)


def _silence_broken_pipe_stdout() -> None:
    try:
        devnull_fd = os.open(os.devnull, os.O_WRONLY)
        try:
            os.dup2(devnull_fd, sys.stdout.fileno())
        finally:
            os.close(devnull_fd)
    except (OSError, ValueError, AttributeError):
        pass


def main(argv: Sequence[str] | None = None) -> int:
    """Execute eng-standards with clean SIGPIPE(141)/SIGINT(130) handling and POSIX exit codes."""
    parser = build_parser()
    try:
        parsed = parser.parse_args(argv)
        if parsed.show_help:
            print(_HELP_TEXT.rstrip())
            sys.stdout.flush()
            return 0
        if not parsed.subcommand:
            parser.error("Provide a subcommand: list, show, search, or verify (try --help)")
        output_format = "json" if parsed.json_flag else parsed.output_format
        repo_root = (parsed.root or DEFAULT_REPO_ROOT).expanduser().resolve()
        exit_code = _dispatch_command(parsed, repo_root, output_format)
        sys.stdout.flush()
        return exit_code
    except SystemExit as exit_signal:
        try:
            sys.stdout.flush()
        except BrokenPipeError:
            _silence_broken_pipe_stdout()
            return 141
        return exit_signal.code if isinstance(exit_signal.code, int) else 2
    except BrokenPipeError:
        _silence_broken_pipe_stdout()
        return 141
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
