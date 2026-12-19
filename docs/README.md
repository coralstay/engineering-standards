---
title: engineering-standards-docs-index
description: engineering-standards 저장소의 3대 공학 표준 기준서, 분류·감사 문서, 실무 템플릿 및 공식 출처 전체 색인
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# engineering-standards 전체 문서 색인

<!-- [왜] 저장소에 축적된 메타 문서, 3대 공학 표준 기준서, 실무 템플릿, 참고 문헌을 한 화면에서 탐색할 수 있는 단일 색인을 제공한다. -->
<!-- [동작] 분류·감사 문서, SWEBOK·PMBOK·Software Testing 기준서 6종, 실무 템플릿 2종, 명령줄 조회 방법과 심화 로드맵 링크를 표로 정리한다. -->
<!-- [확인] eng-standards list, eng-standards verify --strict, docsync check --strict . 실행으로 모든 경로의 실존과 링크 정합성을 검증한다. -->
<!-- [한계] 신규 기준서나 템플릿을 추가할 때 이 색인과 루트 README.md의 문서 지도를 함께 갱신해야 한다. -->

---

## 1. 아카이브 메타 · 분류 · 감사 문서

| 문서 | 역할 | 설명 |
| :--- | :--- | :--- |
| [README.md](../README.md) | 저장소 대문 | 5단 요약 카드, 핵심 구조, 빠른 시작, 전체 문서 지도, 적용 경계 및 라이선스 |
| [docs/taxonomy.md](./taxonomy.md) | 체계 분류 · 읽기 순서 | 마틴 파울러·닐 포드 참고 원칙, 자매 저장소 경계, `Why · How · Verify · Limit` 설계 결정, 7단계 읽기 순서 |
| [docs/audit-ledger.md](./audit-ledger.md) | 출처 · 감사 원장 | 로컬 격리 원서 PDF 5종 `SHA-256` 인벤토리, 저작권 반출 통제 규칙, 무결성 감사 명령 6종 |
| [references/README.md](../references/README.md) | 공식 출처 · 참고 문헌 | 국제 표준 공식 배포처 URL, 아키텍처 기준 문헌, `freeride` 연계 테스트 서적 5권 목록 |

---

## 2. 3대 공학 표준 기준서 (`docs/`)

| 표준군 | 문서 | 핵심 범위 | 근거 판본 |
| :--- | :--- | :--- | :--- |
| **SWEBOK V4.0a** | [docs/swebok-v4/01-overview-and-18-kas.md](./swebok-v4/01-overview-and-18-kas.md) | 18개 지식 영역 원서 본문 페이지(`p.43~367`) · 토픽 · `Appendix B`(170+ 국제 표준) · `Ch 16 §9.6 AI for SE / SE for AI` | `SWEBOK Guide V4.0a` (Aug 2026, 411p) |
| **SWEBOK V4.0a** | [docs/swebok-v4/02-lifecycle-quality-gates.md](./swebok-v4/02-lifecycle-quality-gates.md) | 원서 `Ch 01~13` · `Ch 18` · `Appendix B` 기반 6단계 결정론적 생명주기 품질 게이트 및 공학 불변식 4원칙 | `SWEBOK Guide V4.0a` · `ISO/IEC/IEEE 12207:2017` |
| **PMBOK 8th** | [docs/pmbok-8th/01-principles-and-domains.md](./pmbok-8th/01-principles-and-domains.md) | 6대 원칙 · 5대 포커스 영역 · `Table 2-1` 7개 도메인 × 40개 프로세스 정본 매트릭스 · 4단계 테일러링 · `Appendix X3` 인공지능 3단계 | `PMBOK Guide 8th Edition` (`ANSI/PMI 99-001-2025`, 335p) |
| **PMBOK 8th** | [docs/pmbok-8th/02-backlog-and-adr-mapping.md](./pmbok-8th/02-backlog-and-adr-mapping.md) | `Backlog.md` · 아키텍처 결정 기록(ADR) · 에이전트 운영 체제 1:1 실무 매핑 및 `Appendix X3` 배치 기준 | `PMBOK Guide 8th Edition` (`Table 2-1`, `Table 4-1`, `Appendix X3`) |
| **Software Testing** | [docs/testing-standards/01-overview-and-standards-map.md](./testing-standards/01-overview-and-standards-map.md) | 4대 테스트 표준 체계 및 로컬 3종 PDF(`CTFL v4.0.1` · `CT-AI v2.0 GA` · `ASVS v5.0.0`) 목차 · `freeride` 테스트 서적 5권 연계 | `ISO 29119` · `ISTQB` · `IEEE 1012-2024` · `ASVS v5.0.0` |
| **Software Testing** | [docs/testing-standards/02-ai-and-deterministic-test-gates.md](./testing-standards/02-ai-and-deterministic-test-gates.md) | 결정론적 코드 대 인공지능 컴포넌트 검증 경계 · `IEEE 1012-2024` 4단계 무결성 등급(사내 3단계 축약 매핑) · 가짜 통과 차단 4대 불변식 | `ISTQB CT-AI v2.0` · `TR 29119-11` · `IEEE 1012-2024` · `ASVS v5.0.0` |

---

## 3. 실무 템플릿 (`templates/`)

| 템플릿 | 적용 시점 | 표준 근거 |
| :--- | :--- | :--- |
| [templates/project-charter-pmbok8-template.md](../templates/project-charter-pmbok8-template.md) | 신규 저장소 개설 · 대형 마일스톤 착수 · 아키텍처 전면 개편 전 | `PMBOK 8th Table 4-1`(p.181) Project Charter 12요소 · Scope Statement 4요소 · `Figure 4-5` RBS |
| [templates/test-plan-29119-istqb-template.md](../templates/test-plan-29119-istqb-template.md) | 신규 기능 · 명령줄 도구 · 파이프라인 · 인공지능 워크플로 테스트 착수 전 | `ISO 29119-3` · `ISTQB v4.0.1 / CT-AI v2.0` · `IEEE 1012-2024` · `OWASP ASVS v5.0.0` |

---

## 4. 명령줄 조회 및 원서 심화 로드맵

- **로컬 명령줄 조회**: `~/githubs/bin/eng-standards list --json`, `~/githubs/bin/eng-standards show <id>`, `~/githubs/bin/eng-standards search "<keyword>"`, `~/githubs/bin/eng-standards verify --strict`.
- **원서 심화 로드맵 단일 정본**: 중복 관리를 막기 위해 3대 공학 표준(`SWEBOK V4.0a` · `PMBOK 8th` · `Software Testing`) 원서 심화 체크리스트는 워크스페이스 통합 할 일·분기점·한계 문서인 [`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md` §1.1](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#11-전역-횡단--저빈도---3대-공학-표준-원서-심화) 한 곳에서 관리합니다.
