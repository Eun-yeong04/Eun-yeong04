# 온라인 사업제작소

메인 에이전트 1개가 4개의 수익화 사업팀(유튜브 쇼츠제작소 · 온라인쇼핑몰 판매 · 온라인 마케팅 · 온라인 출판사)을 지휘하고, 필요하면 새 사업팀을 추가하는 멀티 에이전트 시스템입니다.

## 쉬운 요약: 이 규칙이 하는 일

- **회사 조직도처럼 움직입니다.** 대표(사용자) → 총괄 매니저(메인 에이전트) → 사업부 4곳(서브에이전트) → 사업부마다 실무 팀 4개.
- **지시는 위에서 아래로, 보고는 한 단계씩 위로.** 사업부끼리 직접 일을 주고받지 않고 항상 총괄 매니저를 거칩니다.
- **중요한 순간에는 반드시 대표에게 묻습니다.** ① 새 기획을 확정할 때 ② 실제로 올리거나·팔거나·돈이 나가기 직전 ③ 에이전트 규칙을 크게 바꿀 때.
- **실패해도 멈추지 않습니다.** 같은 작업은 최대 2번까지 다시 시도하고, 그래도 안 되면 대표의 '승인함'에 올립니다. 한 사업부가 막혀도 나머지는 계속 일합니다.
- **하면 안 되는 일이 정해져 있습니다.** 허위·과장 광고, 뒷광고, 저작권 침해, 개인정보 노출, 승인 없는 결제·발행 등.
- **새 사업팀도 같은 틀로 추가합니다.** 이름·목표·팀 구성·권한·호출 조건만 입력하면 표준 틀에서 자동으로 만들어지고, 대표가 승인하면 바로 활성화됩니다.

## 파일 안내

| 파일 | 내용 |
|---|---|
| [`AGENTS.md`](AGENTS.md) | 모든 에이전트가 따르는 최상위 규칙 (역할·권한·보고·승인·품질·금지사항) |
| [`agents/main-orchestrator/`](agents/main-orchestrator/) | 메인 에이전트 규칙 |
| [`agents/youtube-shorts/`](agents/youtube-shorts/) | AGENT 01 유튜브 쇼츠제작소 + 4개 팀 프롬프트 |
| [`agents/online-shop/`](agents/online-shop/) | AGENT 02 온라인쇼핑몰 판매 + 4개 팀 프롬프트 |
| [`agents/online-marketing/`](agents/online-marketing/) | AGENT 03 온라인 마케팅(인스타·스레드·X) + 4개 팀 프롬프트 |
| [`standalone/online-publishing/`](standalone/online-publishing/) | (독립) 온라인 출판사 — 2026-12-15 별도 프로젝트 '온라인 출판사'로 분리, 사업제작소에서는 쓰지 않음 |
| [`agents/_template/`](agents/_template/) | 신규 에이전트 복사용 기본 틀 (기획·리서치 / 제작·실행 / 검수·패키징 / 운영·개선) |
| [`agents/_schema/manifest.schema.json`](agents/_schema/manifest.schema.json) | 에이전트 정의 검증 규칙 |
| [`agents/registry.json`](agents/registry.json) | 등록된 에이전트 목록 (대시보드가 읽는 파일) |
| [`docs/new-agent-guide.md`](docs/new-agent-guide.md) | 신규 에이전트 추가 절차 |
| [`runs/README.md`](runs/README.md) | 실행 기록 폴더 구조 |

## 규칙 점검

```bash
python tools/validate_agents.py
```

에이전트 파일을 고친 뒤 실행하면 빠진 파일, 팀 순서 오류, 레지스트리 불일치를 알려 줍니다.
