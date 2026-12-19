---
title: engineering-standards-audit-ledger
description: 로컬 격리 원서·공식 PDF 5종(raw/) SHA-256 인벤토리, 저작권 반출 통제 규칙 및 저장소 무결성 감사 기준 원장
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 원서 출처 및 무결성 감사 원장

<!-- [왜] 공개 기준서가 실제 보유한 원서·공식 PDF 판본에 근거함을 SHA-256 해시로 증명하고, 저작권 원문이 Git에 혼입되지 않도록 감사 기준을 고정한다. -->
<!-- [동작] raw/ 디렉터리 PDF 5종의 서지·쪽수·크기·SHA-256 앞 12자리, .gitignore 격리 규칙, 결정론적 검증 명령 6종과 문서일치 산출물 경로를 기록한다. -->
<!-- [확인] shasum -a 256 raw/*.pdf, git ls-files '*.pdf' '*.epub' 'raw/*', eng-standards verify --strict, docsync check --strict ., source-header lint --strict . 실행으로 확인한다. -->
<!-- [한계] 로컬 raw/ 파일이 없는 클론 환경에서는 공개 기준서 정합성과 PDF 미추적(0건) 검증만 실행할 수 있으며, 원서 해시 대조는 원서 보유 로컬 환경에서 수행한다. -->

---

## 1. 로컬 원서 · 공식 PDF 인벤토리 (`raw/` — `.gitignore` 영구 격리)

아래 5종 파일은 로컬 `raw/` 디렉터리에 보관하며 `.gitignore`로 Git 추적에서 영구 제외합니다. 모든 해시는 `shasum -a 256 raw/*.pdf`로 실측 대조했습니다.

| 로컬 파일 (`git` 미추적) | 공식 판본 · 서지 정보 | 쪽수 · 크기 | `SHA-256` 앞 12자리 | 출처 |
| :--- | :--- | :---: | :---: | :--- |
| `raw/swebok-v4.pdf` | **SWEBOK Guide V4.0a** *(Aug 2026 · Ed. Hironori Washizaki · ISBN `978-0-7695-0000-3`)* | `411p` · `5.7 MB` | `0c9db4da0b24` | IEEE Computer Society 공식 PDF |
| `raw/PMBOK-8th.pdf` | **PMBOK Guide 8th Edition** *(`ANSI/PMI 99-001-2025` · ISBN `978-1-62825-829-5` / `830-1`)* | `335p` · `114 MB` | `11aeba538850` | Google Drive `drive:072` 동기화본 |
| `raw/istqb-ctfl-v4.pdf` | **ISTQB CTFL Syllabus v4.0.1** *(©2024 ISTQB)* | `78p` · `1.0 MB` | `3b072f81db5c` | [ISTQB CTFL v4.0](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) 공식 무료 PDF |
| `raw/istqb-ct-ai-v2.pdf` | **ISTQB CT-AI Syllabus v2.0 GA** *(Released 2026-04-17)* | `93p` · `1.1 MB` | `02160246f3d2` | [ISTQB CT-AI v2.0](https://istqb.org/certifications/certified-tester-ai-testing-ct-ai/) 공식 무료 PDF |
| `raw/owasp-asvs-5.0.0.pdf` | **OWASP ASVS v5.0.0** *(May 2025 · `V1~V17`)* | `120p` · `496 KB` | `0b2f1eb5723c` | [OWASP ASVS v5.0](https://asvs.dev/) 공식 GitHub Release PDF |

- **합계**: 5종 PDF · 총 `1,037쪽` · Git 추적 대상 `0건`.

---

## 2. 저작권 격리 및 반출 통제 규칙

1. **원본 바이너리 커밋 금지**: `.gitignore`에 `raw/`, `*.pdf`, `*.epub`을 등록해 유료 원서(`PMBOK 8th`, `SWEBOK V4.0a`) 및 공식 PDF가 Git 이력에 포함되지 않도록 차단합니다.
2. **원문 복제 금지**: `docs/`와 `templates/`에는 원서 본문을 전재하지 않고, 검증된 판본·장절·표 색인에 근거한 자체 요약 기준서와 워크스페이스 매핑만 기록합니다.
3. **로컬 정보 반출 차단**: 공개 마크다운과 `docs/docsync/` 산출물에는 로컬 홈 절대 경로, 로컬 호스트명, 자격 증명 토큰을 포함하지 않습니다(`docsync` 유출 검사 적용).
4. **백업 파일 격리**: `*.bak` 격리 파일 링크를 `README.md`에 연결하지 않습니다(`eng-standards verify --strict` 및 `docsync check --strict` 이중 차단).

---

## 3. 결정론적 무결성 감사 명령 및 판정 기준

| 감사 항목 | 실행 명령 | 통과 기준 |
| :--- | :--- | :--- |
| **문서일치 · 포맷 검증** | `~/githubs/bin/docsync check --strict .` | `verdict=PASS`, `findings=0` (매니페스트 v2 · 필수 문서 4역할 · 5단 요약 · 5절 · 표 · 상대 링크 · 유출 0건) |
| **표준 CLI 자체 검증** | `~/githubs/bin/eng-standards verify --strict` | `Verification: PASS` (`errors=0`, `warnings=0`, 전 문서 `description` 보유 및 `README.md` 링크 유효) |
| **파일 머리말 규약 검증** | `~/githubs/bin/source-header lint --strict .` | 종료 코드 `0`, `errors=0`, `warnings=0` (`YAML` 7필드 준수) |
| **CLI 단위 테스트** | `python3 -B -m unittest discover -s tests -p test_eng_standards_cli.py` | 전 테스트 통과 (`OK`, 종료 코드 `0`) |
| **저작권 파일 미추적 확인** | `git ls-files '*.pdf' '*.epub' 'raw/*'` | 표준 출력 0줄 (`0건` 추적) |
| **로컬 원서 해시 대조** | `shasum -a 256 raw/*.pdf` | 5종 파일 `SHA-256` 앞 12자리가 제1절 원장과 100% 일치 *(원서 보유 로컬 환경 전용)* |

---

## 4. 문서일치 산출물 경로

- **단일 사실 원장**: [`docs/docsync/facts.v1.json`](./docsync/facts.v1.json) (`mode: archive`, 원시 빌드 수집기 `0`건)
- **증거 매니페스트**: [`docs/docsync/evidence.v1.json`](./docsync/evidence.v1.json) (`facts.v1.json`의 `SHA-256` 해시 기록)
- **구 포맷 아카이브 경로**: `docs/.legacy` (전환 이전 구 포맷 문서 보존용 예약 경로)

전체 문서 목록은 [docs/README.md](./README.md)에서, 외부 공식 표준 URL과 참고 문헌은 [references/README.md](../references/README.md)에서 확인합니다.
