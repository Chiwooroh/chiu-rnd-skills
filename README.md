# KOTI R&D 연구 파이프라인 스킬 묶음

KOTI 연구팀 `researcher`(한지평) 에이전트가 사용하는 **연구 파이프라인 스킬** 모음입니다.
트렌드탐색 → 과제획득 → 가설설계 → 실험설계 → EDA → 공간분석 → 통계분석 → 지도/그림/표 →
논문집필 → 코드리뷰 → 피어리뷰 → 저널투고 → 보고서생성까지
연구 전 과정을 단계별 스킬로 오케스트레이션합니다.

## 설치
[koti-research-team](https://github.com/Chiwooroh/koti-research-team) 템플릿의 설치 스크립트로 자동 설치됩니다:
```bash
python scripts/install_skills.py          # 프로젝트 skills/ 에
python scripts/install_skills.py --user   # ~/.claude/skills/ 에
```
또는 직접:
```bash
git clone https://github.com/Chiwooroh/koti-rnd-skills skills/research-pipeline
```

## 마스터 오케스트레이터
- `research-pipeline` — 트렌드탐색→과제획득→가설→실험→분석→시각화→집필→리뷰→투고→보고서 E2E

## 에이전트 아키텍처

```
L0 (research-pipeline orchestrator)
│
├── professor           — 감독: 계획, 검토, 승인, 위임
│
├── trend-scanner       — 연구 트렌드·정책 동향 탐색
├── grant-writer        — 연구과제 제안서·예산서 작성
├── research-designer   — 가설 설계, 문헌 탐색, EDA
├── experiment-tracker  — 실험 설계·등록·추적
├── data-analyst        — EDA + 통계적 가설 검정
├── spatial-analyst     — 공간통계, GWR, 네트워크, 접근성
├── visual-designer     — 학술 그림·표·캡션
├── gis-mapper          — 지도 제작·공간 데이터 시각화
├── manuscript-writer   — 논문 전체 섹션 집필
├── doc-generator       — PDF/PPTX/DOCX/XLSX 자동 생성
├── peer-reviewer       — 도메인/통계/신규성 리뷰
├── code-reviewer       — 분석 코드 품질·재현성 리뷰
└── publisher           — 참고문헌, 저널 선택, 포맷팅, 투고
```

## 단계별 스킬
| 단계 | 스킬 |
|------|------|
| 트렌드 | trend-scanner |
| 과제획득 | grant-writer |
| 가설 | hypothesis-design · hypothesis-plan · hypothesis-validation |
| 실험관리 | experiment-tracker |
| EDA | eda · eda-distribution · eda-correlation · eda-survival · eda-report |
| 공간분석 | spatial-analyst |
| 통계분석 | analysis · analysis-plan · analysis-execution · analysis-hypothesis |
| 지도 | gis-mapper |
| 그림·표 | figure-table · design-figures · design-tables · design-captions |
| 집필 | writing · write-intro · write-methods · write-results · write-discussion · write-conclusion · write-abstract |
| 문서생성 | doc-generator |
| 참고문헌 | reference-management · paper-search · references-intro · references-methods · references-discussion · citation-manage · openalex-zotero |
| 코드리뷰 | code-reviewer · ponytail · ponytail-review · ponytail-audit · ponytail-debt |
| 피어리뷰 | peer-review · review-domain · review-stats · review-novelty · review-report |
| 투고 | submission · review-submission · select-journal · formatting-guideline · formatting-check |
| 유틸 | skill-creator |

## 코드 품질 (Ponytail 통합)
[Ponytail](https://github.com/DietrichGebert/ponytail) (MIT License) 스킬을 통합하여 분석 코드 품질을 관리합니다:
- `ponytail` — YAGNI, stdlib 우선, 최소 코드 원칙
- `ponytail-review` — diff 단위 과잉 엔지니어링 리뷰
- `ponytail-audit` — 레포 전체 과잉 엔지니어링 감사
- `ponytail-debt` — 의도적 단순화 추적 대장

## 라이선스 / 출처
- 대부분의 스킬은 KOTI 연구팀(저자) 저작물입니다.
- `skill-creator/` 는 **Anthropic, PBC**의 Apache License 2.0 자산입니다. 해당 폴더의
  `LICENSE.txt` 원문을 유지하며, 자세한 출처는 [`NOTICE`](NOTICE) 참조.
- `ponytail*` 스킬은 [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)의 **MIT License** 자산입니다.
- 일부 에이전트는 [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)를 참고하여 교통 연구 맥락에 맞게 재작성하였습니다 (MIT License).
- Anthropic 독점 라이선스(재배포 금지)인 문서 스킬(docx/pdf/pptx/xlsx/doc-coauthoring)은
  본 저장소에 **포함하지 않습니다**. 필요 시 Anthropic 공식 채널에서 받으세요.
