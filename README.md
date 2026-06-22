# KOTI R&D 연구 파이프라인 스킬 묶음

KOTI 연구팀 `researcher`(한지평) 에이전트가 사용하는 **연구 파이프라인 스킬** 모음입니다.
가설 설계 → EDA → 통계분석 → 그림/표 → 논문 집필 → 참고문헌 → 피어리뷰 → 저널 투고까지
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
- `research-pipeline` — 가설→분석→시각화→집필→리뷰→투고 E2E

## 단계별 스킬
| 단계 | 스킬 |
|------|------|
| 가설 | hypothesis-design · hypothesis-plan · hypothesis-validation |
| EDA | eda · eda-distribution · eda-correlation · eda-survival · eda-report |
| 분석 | analysis · analysis-plan · analysis-execution · analysis-hypothesis |
| 그림·표 | figure-table · design-figures · design-tables · design-captions |
| 집필 | writing · write-intro · write-methods · write-results · write-discussion · write-conclusion · write-abstract |
| 참고문헌 | reference-management · paper-search · references-intro · references-methods · references-discussion · citation-manage · openalex-zotero |
| 피어리뷰 | peer-review · review-domain · review-stats · review-novelty · review-report |
| 투고 | submission · review-submission · select-journal · formatting-guideline · formatting-check |
| 유틸 | skill-creator |

## 라이선스 / 출처
- 대부분의 스킬은 KOTI 연구팀(저자) 저작물입니다.
- `skill-creator/` 는 **Anthropic, PBC**의 Apache License 2.0 자산입니다. 해당 폴더의
  `LICENSE.txt` 원문을 유지하며, 자세한 출처는 [`NOTICE`](NOTICE) 참조.
- ⚠️ Anthropic 독점 라이선스(재배포 금지)인 문서 스킬(docx/pdf/pptx/xlsx/doc-coauthoring)은
  본 저장소에 **포함하지 않습니다**. 필요 시 Anthropic 공식 채널에서 받으세요.
