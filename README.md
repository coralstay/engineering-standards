---
title: engineering-standards
description: SWEBOK Guide V4.0a · PMBOK Guide 8th Edition · Software Testing 국제 표준(ISO 29119 · ISTQB CTFL v4.0.1 / CT-AI v2.0 · IEEE 1012-2024 · OWASP ASVS v5.0.0) 원서 기반 3대 공학 표준 저장소
authors: [coralstay, ai-antigravity]
license: AGPL-3.0-only
status: draft
created_date: '2026-12-10'
updated_date: '2026-12-19'
---

# engineering-standards

<!-- [왜] 워크스페이스 전역의 공학 판단·거버넌스·테스팅 기준을 실행 도구 저장소와 분리된 원서 기반 참고 정본으로 유지한다. -->
<!-- [동작] 로컬 격리 원서 PDF 5종에 근거한 기준서 6편·실무 템플릿 2종·분류/감사 문서를 관리하고 eng-standards 읽기 전용 명령줄 도구로 조회·검증한다. -->
<!-- [확인] eng-standards verify --strict, docsync check --strict ., source-header lint --strict ., unittest 단위 테스트 통과로 검증한다. -->
<!-- [한계] 저작권 원문 PDF는 .gitignore(raw/)로 영구 격리하며, 본 저장소의 표준 문서는 마틴 파울러·닐 포드 아키텍처 정의 아래 참고 자료로만 활용한다. -->

- **소개**: `coralstay` 워크스페이스 전역의 엔지니어링 판단·품질·테스트 참고 원천인 3대 국제 공학 표준(`SWEBOK Guide V4.0a` · `PMBOK Guide 8th Edition` · `Software Testing` 표준군)을 로컬 보유 원서·공식 실러버스 PDF 5종에 직접 근거해 체계화한 참고 아카이브 및 읽기 전용 조회 도구(`eng-standards`) 저장소입니다.
- **실측 · 특징**: 로컬 원서 PDF 5종(총 `1,037쪽`, `SHA-256` 대조, Git 추적 `0건`)에 근거한 표준 기준서 6편·메타 문서 3편·실무 템플릿 2종과 표준 6키 JSON/NDJSON 출력 지원 조회기(`eng-standards.py`)를 제공하며, 실행 감사 도구는 자매 저장소로 분리했습니다.
- **핵심 정본 · 읽기 순서**: [체계 분류 · 7단계 읽기 순서](docs/taxonomy.md) · [SWEBOK V4.0a 18개 지식 영역](docs/swebok-v4/01-overview-and-18-kas.md) · [PMBOK 8th 40개 프로세스](docs/pmbok-8th/01-principles-and-domains.md) · [테스트 표준 총괄](docs/testing-standards/01-overview-and-standards-map.md)
- **체계 · 문서 지도**: [체계 분류 · 읽기 순서](docs/taxonomy.md) · [전체 문서 색인](docs/README.md) · [프로젝트 헌장 템플릿](templates/project-charter-pmbok8-template.md) · [경량 테스트 계획서 템플릿](templates/test-plan-29119-istqb-template.md)
- **감사 · 출처**: [원서 출처 · 무결성 감사 원장](docs/audit-ledger.md) · [공식 표준 출처 · 참고 문헌](references/README.md)

---

## 1. 핵심 구조

```mermaid
flowchart LR
    subgraph Raw["로컬 원서 · 공식 PDF (raw/ — .gitignore 격리)"]
        R1["swebok-v4.pdf (411p)"]
        R2["PMBOK-8th.pdf (335p)"]
        R3["istqb-ctfl-v4.pdf (78p)\nistqb-ct-ai-v2.pdf (93p)\nowasp-asvs-5.0.0.pdf (120p)"]
    end

    subgraph Archive["engineering-standards (Git 공개 아카이브)"]
        D1["docs/swebok-v4/\n18 KA · Appendix B · 6단계 품질 게이트"]
        D2["docs/pmbok-8th/\n6 원칙 · Table 2-1 (40 프로세스) · Appendix X3"]
        D3["docs/testing-standards/\nISO 29119 · ISTQB v4.0.1/CT-AI v2.0 · ASVS v5.0"]
        META["docs/taxonomy.md · docs/audit-ledger.md\ndocs/README.md · references/README.md"]
        TPL["templates/\nPMBOK 8th Table 4-1 헌장\nISO 29119/ISTQB 테스트 계획서"]
        CLI["eng-standards.py\nlist · show · search · verify"]
    end

    R1 --> D1
    R2 --> D2 --> TPL
    R3 --> D3 --> TPL
    META -. 색인·감사 .-> CLI
    D1 --> CLI
    D2 --> CLI
    D3 --> CLI
    TPL --> CLI
```

---

## 2. 저장소 구조

```text
engineering-standards/
├── README.md                                  # 5단 요약 대문 및 문서 지도
├── eng-standards.py                           # 표준 문서·템플릿 읽기 전용 조회·검색·검증 CLI
├── docs/
│   ├── README.md                              # 전체 문서·템플릿 색인
│   ├── taxonomy.md                            # 아키텍처 참고 원칙 · 자매 저장소 경계 · 7단계 읽기 순서
│   ├── audit-ledger.md                        # 로컬 PDF 5종 SHA-256 원장 · 저작권 격리 · 감사 명령
│   ├── swebok-v4/                             # SWEBOK V4.0a 18개 지식 영역 및 6단계 품질 게이트
│   ├── pmbok-8th/                             # PMBOK 8th 40개 프로세스 및 Backlog·ADR 매핑
│   ├── testing-standards/                     # ISO 29119 · ISTQB · IEEE 1012-2024 · OWASP ASVS v5.0
│   └── docsync/                               # 문서일치 사실 원장(facts.v1.json) 및 증거 매니페스트
├── templates/                                 # PMBOK 8th 헌장 및 ISO 29119/ISTQB 경량 테스트 계획서
├── references/README.md                       # 국제 표준 공식 배포처 URL 및 연계 도서 목록
├── tests/test_eng_standards_cli.py            # eng-standards CLI 단위 테스트
└── raw/                                       # 원서·공식 PDF 5종 (.gitignore 영구 격리, 미추적)
```

---

## 3. 빠른 시작

```bash
# 문서·템플릿 목록 조회 및 키워드 검색 (평문 / JSON / NDJSON 지원)
~/githubs/bin/eng-standards list
~/githubs/bin/eng-standards search "ISO 29119"
~/githubs/bin/eng-standards show 01-overview-and-18-kas --json

# 저장소 무결성·문서일치·머리말·단위 테스트 검증
~/githubs/bin/eng-standards verify --strict
~/githubs/bin/docsync check --strict .
~/githubs/bin/source-header lint --strict .
python3 -B -m unittest discover -s tests -p test_eng_standards_cli.py
```

---

## 4. 문서 지도

| 구분 | 문서 경로 | 핵심 내용 |
| :--- | :--- | :--- |
| **분류 · 원칙** | [docs/taxonomy.md](docs/taxonomy.md) | 마틴 파울러·닐 포드 참고 원칙, 자매 저장소 분담, `Why · How · Verify · Limit`, 7단계 읽기 순서 |
| **출처 · 감사** | [docs/audit-ledger.md](docs/audit-ledger.md) | 로컬 원서 PDF 5종 `SHA-256` 인벤토리, `.gitignore` 저작권 격리, 무결성 감사 명령 6종 |
| **전체 색인** | [docs/README.md](docs/README.md) | 전 기준서·템플릿 통합 목차 및 `github-gardenning` 원서 심화 로드맵 연결 |
| **참고 문헌** | [references/README.md](references/README.md) | 3대 공학 표준 공식 배포처 URL, 아키텍처 정의 문헌, `freeride` 테스트 서적 5권 |
| **SWEBOK V4.0a** | [docs/swebok-v4/01-overview-and-18-kas.md](docs/swebok-v4/01-overview-and-18-kas.md) | 18개 지식 영역(`p.43~367`) · `Appendix B` 170+ 국제 표준 · `Ch 16 §9.6 AI for SE / SE for AI` |
| **SWEBOK V4.0a** | [docs/swebok-v4/02-lifecycle-quality-gates.md](docs/swebok-v4/02-lifecycle-quality-gates.md) | `Ch 01~13` · `Ch 18` · `Appendix B` 기반 6단계 결정론적 생명주기 품질 게이트 |
| **PMBOK 8th** | [docs/pmbok-8th/01-principles-and-domains.md](docs/pmbok-8th/01-principles-and-domains.md) | 6대 원칙 · 5대 포커스 영역 · `Table 2-1` 7개 도메인 × 40개 프로세스 · `Appendix X3` 인공지능 3단계 |
| **PMBOK 8th** | [docs/pmbok-8th/02-backlog-and-adr-mapping.md](docs/pmbok-8th/02-backlog-and-adr-mapping.md) | `Backlog.md` · 아키텍처 결정 기록(ADR) · 에이전트 운영 체제 1:1 실무 매핑 |
| **Testing 표준** | [docs/testing-standards/01-overview-and-standards-map.md](docs/testing-standards/01-overview-and-standards-map.md) | 4대 테스트 표준 체계 · 로컬 3종 PDF(`CTFL v4.0.1` · `CT-AI v2.0 GA` · `ASVS v5.0.0`) 목차 |
| **Testing 게이트** | [docs/testing-standards/02-ai-and-deterministic-test-gates.md](docs/testing-standards/02-ai-and-deterministic-test-gates.md) | 결정론적 코드 대 인공지능 검증 경계 · `IEEE 1012-2024` 무결성 등급(사내 Tier 1~3) · 가짜 통과 차단 |
| **헌장 템플릿** | [templates/project-charter-pmbok8-template.md](templates/project-charter-pmbok8-template.md) | `PMBOK 8th Table 4-1`(p.181) Project Charter 12요소 · Scope Statement 4요소 · `Figure 4-5` RBS |
| **테스트 계획서** | [templates/test-plan-29119-istqb-template.md](templates/test-plan-29119-istqb-template.md) | `ISO 29119-3` · `ISTQB v4.0.1 / CT-AI v2.0` · `ASVS v5.0` 경량 테스트 계획서 템플릿 |

---

## 5. 적용 경계 및 라이선스

- **참고 자료 원칙**: 본 저장소의 모든 표준 문서는 절대 규범이 아니며, 마틴 파울러·닐 포드의 아키텍처 정의(바꾸기 어려운 결정 · 트레이드오프 · 피트니스 함수) 아래 누락 점검과 트레이드오프 분석용 참고 원천으로만 사용합니다([상세 원칙](docs/taxonomy.md)).
- **저작권 및 반출 경계**: 유료 원서와 공식 PDF 원본은 `.gitignore`(`raw/`, `*.pdf`, `*.epub`)로 영구 격리해 Git 이력에 포함하지 않습니다([감사 원장](docs/audit-ledger.md)).
- **자매 저장소 및 로드맵 분리**: 요구사항 정적 린터는 [`requirements-engineering`](https://github.com/coralstay/requirements-engineering)(`req-lint`), 명령줄 계약 감사는 [`engineering-baselines`](https://github.com/coralstay/engineering-baselines)(`cli-audit`), 3대 표준 원서 심화 로드맵은 [`github-gardenning/PROJECT_LIMITS_AND_IDEAS.md` §1.1](https://github.com/coralstay/github-gardenning/blob/main/PROJECT_LIMITS_AND_IDEAS.md#11-전역-횡단--저빈도---3대-공학-표준-원서-심화)에서 단일 정본으로 관리합니다.
- **라이선스**: 공개 기준서·템플릿·도구 코드는 [`AGPL-3.0-only`](LICENSE)를 따릅니다.
