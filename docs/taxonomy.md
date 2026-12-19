---
title: engineering-standards-taxonomy
description: SWEBOK V4.0a · PMBOK 8th · Software Testing 3대 공학 표준 분류 체계, 아키텍처 참고 원칙, 자매 저장소 경계 및 권장 읽기 순서
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 공학 표준 분류 체계 및 읽기 순서

<!-- [왜] 3대 국제 공학 표준 기준서와 템플릿이 어떤 원칙 아래 참고 자료로 위치하며, 어떤 순서로 읽고 자매 저장소와 어떻게 역할을 나누는지 단일 정본으로 고정한다. -->
<!-- [동작] 아키텍처 참고 원칙(마틴 파울러·닐 포드), 자매 저장소 경계, 설계 결정(Why·How·Verify·Limit), 7단계 권장 읽기 순서를 표와 링크로 제공한다. -->
<!-- [확인] eng-standards verify --strict, docsync check --strict ., source-header lint --strict . 실행으로 링크·표·머리말 정합성을 검증한다. -->
<!-- [한계] 개별 표준의 장절·표 상세 내용은 각 하위 기준서(docs/swebok-v4/, docs/pmbok-8th/, docs/testing-standards/)에 위임한다. -->

---

## 1. 아키텍처 참고 원칙 (마틴 파울러 · 닐 포드 기준)

본 저장소의 모든 표준 문서는 교조적 의무 규범이 아닌 **참고 자료(Reference)**입니다. 작성자는 닐 포드(Neal Ford)와 마틴 파울러(Martin Fowler)의 소프트웨어 아키텍처 정의를 최상위 판단 기준으로 따릅니다.

- **마틴 파울러([Martin Fowler — Software Architecture Guide](https://martinfowler.com/architecture/) · [*Who Needs an Architect?*](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf))**: 아키텍처는 "바꾸기 어려운 중요한 결정들(the important stuff — decisions that are hard to change)"이자 핵심 개발자 간 공유된 이해입니다.
- **닐 포드([*Fundamentals of Software Architecture*](https://fundamentalsofsoftwarearchitecture.com/) · *Software Architecture: The Hard Parts* · [*Building Evolutionary Architectures*](https://evolutionaryarchitecture.com/))**: 아키텍처는 **시스템 구조 · 아키텍처 특성 · 아키텍처 결정 · 설계 원칙**의 조합이며, **제1법칙("소프트웨어 아키텍처의 모든 것은 트레이드오프다")** · **제2법칙("어떻게보다 왜가 더 중요하다")** 및 **피트니스 함수(Fitness Functions)**로 검증합니다 *(보유 서재 `drive:059` · `drive:064` · `drive:055` · `drive:043`)*.
- 따라서 본 저장소의 `SWEBOK` · `PMBOK` · `ISO 29119` · `ISTQB` · `IEEE 1012` · `OWASP ASVS` 문서는 절대 규범이 아니라 **트레이드오프 분석과 누락 점검을 위한 참고 원천**으로 활용합니다.

---

## 2. 자매 저장소 역할 분담

| 저장소 | 명령줄 도구 | 담당 범위 | 경계 |
| :--- | :--- | :--- | :--- |
| [`requirements-engineering`](https://github.com/coralstay/requirements-engineering) | `req-lint` | 요구사항 공학 (`ISO/IEC/IEEE 29148` · `EARS` · 요구사항 추적성 매트릭스) 및 정적 요구사항 린터 | 요구사항 명세·추적성 검증 전담 |
| [`engineering-standards`](https://github.com/coralstay/engineering-standards) *(이 저장소)* | `eng-standards` | `SWEBOK V4.0a` · `PMBOK 8th` · `Software Testing` 3대 공학 표준 원서 기반 기준서 · 템플릿 · 읽기 전용 조회기 | 표준 기준서와 경량 템플릿 보관 전담 |
| [`engineering-baselines`](https://github.com/coralstay/engineering-baselines) | `cli-audit` | 명령줄 인터페이스 표준 10선 · 에이전트 친화 명령줄 규격 및 블랙박스 계약 감사 도구 | 명령줄 인터페이스 실행 계약 감사 전담 |

---

## 3. 설계 결정 (`Why · How · Verify · Limit`)

| 항목 | 내용 |
| :--- | :--- |
| **1. 왜 필요한가 (`Why`)** | 소프트웨어 공학(`SWEBOK`), 프로젝트 거버넌스(`PMBOK`), 소프트웨어 테스팅(`ISO 29119` · `ISTQB` · `IEEE 1012` · `OWASP ASVS`)은 하위 저장소와 에이전트 파이프라인의 상위 판단 기준입니다. 실행 도구 저장소와 분리해 **원서 기반 표준 기준서 전용 저장소**로 독립 관리해야 버전 갱신·챕터별 심화·교차 참조가 일관되게 누적됩니다. |
| **2. 어떻게 동작하는가 (`How`)** | 1) **로컬 원서 레이어 (`raw/`, `.gitignore` 격리)**: 원서·공식 PDF 5종(`swebok-v4.pdf`, `PMBOK-8th.pdf`, `istqb-ctfl-v4.pdf`, `istqb-ct-ai-v2.pdf`, `owasp-asvs-5.0.0.pdf`)을 로컬에 두고 `pdftotext` 및 `doctree ocr`(Apple Vision)로 실제 판권·목차·장절·표·프로세스를 직접 추출·대조합니다.<br>2) **공개 기준서·템플릿 레이어 (`docs/`, `templates/`)**: 원서 저작물을 복제하지 않고 정확한 판본·장절·표 색인에 근거한 독자 기준서와 실무 템플릿(`PMBOK 8th Table 4-1` 헌장, `ISO 29119 / ISTQB / ASVS` 경량 테스트 계획서)을 Git으로 관리하고 `eng-standards`로 조회·검증합니다. |
| **3. 무엇으로 확인하는가 (`Verify`)** | 로컬 `raw/` 5종 PDF `SHA-256` 무결성 검증 및 `git ls-files` PDF 추적 `0건` 확인, `eng-standards verify --strict`, `docsync check --strict .`, `source-header lint --strict .`, `tests/test_eng_standards_cli.py` 단위 테스트 통과로 확인합니다. |
| **4. 적용 경계 및 한계 (`Limit`)** | **저작권 엄수**: 유료 원서(`PMBOK 8th`, `SWEBOK V4.0a`) 및 공식 PDF(`ISTQB`, `ASVS`) 파일 자체는 `.gitignore`로 영구 제외(`raw/`, `*.pdf`, `*.epub`)해 공개 GitHub로 업로드하지 않습니다.<br>**도구 분리**: 실행 가능한 요구사항·계약 감사 도구(`req-lint`, `cli-audit`)는 각 전담 도구 저장소에 두고, 이 저장소는 표준 기준서·템플릿과 읽기 전용 조회·검증기(`eng-standards`)에 집중합니다. |

---

## 4. 3대 공학 표준 분류 및 권장 읽기 순서

| 순서 | 분야 | 대상 문서 | 핵심 내용 및 활용 시점 |
| :---: | :--- | :--- | :--- |
| **1** | 전체 공학 지도 | [docs/swebok-v4/01-overview-and-18-kas.md](./swebok-v4/01-overview-and-18-kas.md) | `SWEBOK V4.0a` 18개 지식 영역(`p.43~367`) · `Appendix B` 170+ 국제 표준 · `Ch 16 §9.6 AI for SE / SE for AI` 확인 시 |
| **2** | 생명주기 품질 게이트 | [docs/swebok-v4/02-lifecycle-quality-gates.md](./swebok-v4/02-lifecycle-quality-gates.md) | 요구사항(`G1`)부터 운영 관측(`G6`)까지 6단계 무-LLM 결정론적 품질 게이트 설계 시 |
| **3** | 프로젝트 거버넌스 | [docs/pmbok-8th/01-principles-and-domains.md](./pmbok-8th/01-principles-and-domains.md) | `PMBOK 8th` 6대 원칙 · 5대 포커스 영역 · `Table 2-1` 7개 도메인 × 40개 프로세스 · `Appendix X3` 인공지능 3단계 확인 시 |
| **4** | 백로그 · 결정 기록 매핑 | [docs/pmbok-8th/02-backlog-and-adr-mapping.md](./pmbok-8th/02-backlog-and-adr-mapping.md) | `Backlog.md` · 아키텍처 결정 기록(Architecture Decision Record) · 에이전트 운영 체제에 `PMBOK 8th`를 1:1 매핑할 때 |
| **5** | 테스트 · 보안 표준 체계 | [docs/testing-standards/01-overview-and-standards-map.md](./testing-standards/01-overview-and-standards-map.md) | `ISO/IEC/IEEE 29119` · `ISTQB CTFL v4.0.1` · `ISTQB CT-AI v2.0 GA` · `IEEE 1012-2024` · `OWASP ASVS v5.0.0` 목차·연계 도서 확인 시 |
| **6** | 결정론 · 인공지능 테스트 게이트 | [docs/testing-standards/02-ai-and-deterministic-test-gates.md](./testing-standards/02-ai-and-deterministic-test-gates.md) | 결정론적 코드 대 확률적 인공지능 검증 경계, `IEEE 1012-2024` 무결성 등급(Level 1~4 -> 사내 Tier 1~3), 가짜 통과 차단 4대 불변식 적용 시 |
| **7** | 실무 착수 템플릿 | [templates/project-charter-pmbok8-template.md](../templates/project-charter-pmbok8-template.md) · [templates/test-plan-29119-istqb-template.md](../templates/test-plan-29119-istqb-template.md) | 신규 저장소·마일스톤 착수 시 헌장(`Table 4-1`) 및 경량 테스트 계획서 작성 시 |

관련 출처 해시와 격리 감사 기준은 [원서 출처 및 무결성 감사 원장](./audit-ledger.md)에서, 외부 공식 배포처와 참고 문헌 목록은 [공식 표준 출처 및 참고 문헌](../references/README.md)에서 확인합니다.
