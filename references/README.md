---
title: engineering-standards-references
description: SWEBOK V4.0a · PMBOK 8th · ISO 29119 · ISTQB · IEEE 1012-2024 · OWASP ASVS v5.0.0 공식 배포처, 아키텍처 문헌 및 연계 실무 도서 목록
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-19'
updated_date: '2026-12-19'
---

# 공식 표준 출처 및 참고 문헌

<!-- [왜] 본 저장소의 모든 기준서와 템플릿이 참조하는 국제 표준 공식 배포처, 아키텍처 정의 문헌, 실무 테스트 도서를 단일 출처 목록으로 보존한다. -->
<!-- [동작] 3대 공학 표준 공식 배포처 URL, 마틴 파울러·닐 포드 아키텍처 문헌, freeride 서재 연계 테스트 도서 5권, 자매 저장소 링크를 표로 정리한다. -->
<!-- [확인] docsync check --strict . 및 source-header lint --strict . 실행으로 표·상대 링크·머리말 형식을 검증한다. -->
<!-- [한계] 외부 URL의 실시간 HTTP 도달성 검사는 오프라인 docsync 검사 범위에 포함되지 않으므로 별도 링크 점검 절차로 확인한다. -->

---

## 1. 3대 공학 표준 공식 배포처

| 표준 · 실러버스 | 발행 기관 | 판본 · 식별자 | 공식 배포처 |
| :--- | :--- | :--- | :--- |
| **SWEBOK Guide V4.0a** | IEEE Computer Society | Aug 2026 · ISBN `978-0-7695-0000-3` | [SWEBOK v4](https://www.computer.org/education/bodies-of-knowledge/software-engineering/v4) · [SWEBOK 메인](https://www.computer.org/education/bodies-of-knowledge/software-engineering) |
| **PMBOK Guide 8th Edition** | Project Management Institute (PMI) | `ANSI/PMI 99-001-2025` · ISBN `978-1-62825-829-5` / `830-1` | [PMI — PMBOK Guide](https://www.pmi.org/standards/pmbok) |
| **ISO/IEC/IEEE 29119** | ISO · IEC · IEEE | `29119-1..5` · `TR 29119-11:2020` | [ISO/IEC/IEEE 29119 포털](https://softwaretestingstandard.org/) |
| **ISTQB CTFL Syllabus** | ISTQB | `v4.0.1` (©2024) | [ISTQB CTFL v4.0](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) |
| **ISTQB CT-AI Syllabus** | ISTQB | `v2.0 GA` (Released 2026-04-17) | [ISTQB CT-AI v2.0](https://istqb.org/certifications/certified-tester-ai-testing-ct-ai/) |
| **IEEE Std 1012-2024** | IEEE Standards Association | System, Software, and Hardware V&V (`2024`) | [IEEE Std 1012-2024](https://standards.ieee.org/ieee/1012/7324/) |
| **OWASP ASVS** | OWASP Foundation | `v5.0.0` (May 2025 · `V1~V17`) | [OWASP ASVS v5.0](https://asvs.dev/) |

로컬 격리 원서 PDF 5종의 `SHA-256` 해시와 쪽수·크기 대조 기록은 [원서 출처 및 무결성 감사 원장](../docs/audit-ledger.md)에 있습니다.

---

## 2. 아키텍처 정의 및 판단 기준 문헌

| 저자 | 문헌 · 자료 | 핵심 관점 | 서재 식별자 / URL |
| :--- | :--- | :--- | :--- |
| **마틴 파울러 (Martin Fowler)** | *Software Architecture Guide* · *Who Needs an Architect?* | 바꾸기 어려운 중요한 결정들과 핵심 개발자 간 공유된 이해 | [Software Architecture Guide](https://martinfowler.com/architecture/) · [Who Needs an Architect? (PDF)](https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf) |
| **닐 포드 (Neal Ford)** 외 | *Fundamentals of Software Architecture* · *Software Architecture: The Hard Parts* · *Building Evolutionary Architectures* | 제1법칙(모든 것은 트레이드오프), 제2법칙(어떻게보다 왜가 중요), 피트니스 함수(Fitness Functions) | [Fundamentals of Software Architecture](https://fundamentalsofsoftwarearchitecture.com/) · [Building Evolutionary Architectures](https://evolutionaryarchitecture.com/) · `drive:059` · `drive:064` · `drive:055` · `drive:043` |

---

## 3. 연관 실무 테스트 도서 (`freeride` 서재 연계)

국제 테스트 표준의 상위 규범을 실제 테스트 코드와 성능 계측에 적용할 때 연계하는 보유 도서 5권입니다.

| # | 저자 · 서명 | ISBN | 서재 식별자 | 주요 적용 영역 |
| :---: | :--- | :--- | :---: | :--- |
| **1** | 블라디미르 코리코프, *단위 테스트* | `9791161755748` | `drive:069` | 좋은 단위 테스트 4대 기둥(회귀 방지·리팩터링 내성·빠른 피드백·유지보수성) |
| **2** | 켄트 벡, *테스트 주도 개발(TDD)* | `9788966261024` | `drive:071` | Red-Green-Refactor 사이클 |
| **3** | 커털린 투도세, *JUnit in Action 3판* | `9788966264483` | `drive:068` | JUnit 기반 테스트 구조 및 확장 |
| **4** | 제프 랭어 외, *자바와 JUnit을 활용한 실용주의 단위 테스트* | `9791160508383` | `drive:070` | BICEP / CORRECT 경계 조건 점검 |
| **5** | 장재만, *Apache JMeter 오픈소스로 대용량 웹 서비스 성능 테스트하기* | `9788968487231` | `drive:067` | 부하·성능 테스트 실측 |

---

## 4. 자매 저장소 및 워크스페이스 통합 로드맵

- **[`requirements-engineering`](https://github.com/coralstay/requirements-engineering)** (`req-lint`): `ISO/IEC/IEEE 29148` · `EARS` · 요구사항 추적성 매트릭스 정적 린터
- **[`engineering-baselines`](https://github.com/coralstay/engineering-baselines)** (`cli-audit`): 명령줄 인터페이스 표준 10선 · 블랙박스 명령줄 계약 감사 도구
- **[`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md` §1.1](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#11-전역-횡단--저빈도---3대-공학-표준-원서-심화)**: 3대 공학 표준 원서 심화 로드맵 단일 정본
- 내부 문서 전체 색인은 [docs/README.md](../docs/README.md), 분류 체계 및 읽기 순서는 [docs/taxonomy.md](../docs/taxonomy.md)를 참고합니다.
