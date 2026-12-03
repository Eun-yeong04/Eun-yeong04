# 신규 서브에이전트 추가 가이드 (5호기 이후)

> 근거: 기획서 3.1 "신규 서브에이전트 생성 기능 명세". 상위 규칙: [`AGENTS.md`](../AGENTS.md) 9장.

## 1. 위저드 입력 항목

| 단계 | 항목 | 예시 | 매니페스트 필드 |
|---|---|---|---|
| ① 기본 정보 | 에이전트명 | 뉴스레터 구독 수익화 에이전트 | `name` |
| | 슬러그/ID | `newsletter` | `id` |
| | 핵심 수익·업무 목표 | 주 1회 뉴스레터 발행으로 유료 구독 전환 | `goal` |
| | 아이콘/색상 | `mail` / `#3B82F6` | `theme` |
| ② 내부 팀 | 기본 4팀 템플릿 불러오기 또는 추가·삭제·이름 변경 | 기획·리서치 / 제작·실행 / 검수·패키징 / 운영·개선 | `teams` |
| ③ 권한·도구 | 사용할 파일 경로 | `agents/newsletter/`, `runs/*/newsletter/` | `permissions.file_paths` |
| | 외부 스크립트·웹훅·MCP 도구 | `mailer-webhook` | `permissions.tools` |
| | 자동 실행 허용 범위 | 초안 작성, 내부 재작업 | `permissions.auto` |
| | 사용자 승인 필수 단계 | 발송 직전, 유료 구독 가격 설정 | `permissions.requires_approval` |
| ④ 라우팅 | 호출 트리거 키워드 | "뉴스레터", "구독", "이메일 발송" | `routing.triggers` |
| | 호출 조건 설명 (라우팅 규칙) | 구독자 대상 이메일 콘텐츠를 만들거나 발송 준비가 필요할 때 | `routing.rule` |

표준 스키마는 세 부분입니다: **manifest.json**(기본 정보·팀 목록·권한), **내부 팀 프롬프트**(`teams/<team_id>/prompt.md`), **라우팅 규칙**(`routing.triggers` + `routing.rule`).

## 2. 생성·등록 절차

1. **검증** — 메인 에이전트가 입력을 [`agents/_schema/manifest.schema.json`](../agents/_schema/manifest.schema.json) 으로 검증합니다. 빠진 항목이 있으면 사용자에게 쉬운 말로 다시 묻습니다.
2. **필수 안전장치 확인** — `requires_approval` 에 다음 3가지가 모두 들어 있는지 확인합니다. 없으면 자동으로 추가하고 끌 수 없습니다. (규칙·워크플로우의 대폭 수정은 AGENTS.md 4장에 따라 모든 에이전트에 공통으로 승인이 필요하므로 따로 적지 않아도 됩니다.)
   - 기획·방향 확정
   - 외부 공개·발행 직전
   - 가격·결제·유료 API 호출 직전
3. **트리거 충돌 확인** — `agents/registry.json` 의 기존 트리거와 겹치는 키워드를 찾아 승인 요청서에 적습니다(예: "영상"은 쇼츠제작소와 겹침).
4. **초안 생성** — [`agents/_template/`](../agents/_template/) 을 `agents/<id>/` 로 복사하고 `<...>` 자리표시자를 채웁니다. `status` 는 `draft`, `version` 은 `0.1.0`.
   - `manifest.json`
   - `orchestrator_rules.md` (사명, 파이프라인, 승인 지점, 완료 기준, 금지사항)
   - `teams/<team_id>/prompt.md` (팀마다 1개)
   - `CHANGELOG.md`
5. **사용자 승인** — "신규 에이전트 등록" 승인 요청을 승인함에 올립니다.
6. **등록** — 승인되면 `status: "active"`, `version: "1.0.0"` 으로 바꾸고 `agents/registry.json` 에 추가합니다. `decisions.log` 에 `REGISTER` 를 기록합니다.
7. **대시보드 반영** — 대시보드는 `registry.json` 을 읽어 좌측 메뉴와 관제 화면 카드를 자동으로 그립니다.
8. **시범 실행** — 샘플 태스크 1건으로 전체 파이프라인을 돌려 보고 결과를 사용자에게 보고합니다.

## 3. 팀을 직접 구성할 때의 규칙

- 팀 수는 1~8개. 기본은 4개입니다.
- 마지막 팀은 반드시 **검수 책임**(에이전트 완료 기준 체크와 `qa_report.md` 작성)을 가집니다.
- 각 팀은 입력·출력·다음 팀(`next`)이 명확해야 합니다. 마지막 팀의 `next` 는 `null`.
- 팀 ID는 영문 소문자·숫자·하이픈만 씁니다.

## 4. 중지·보관

- 일시 중지: `status: "paused"` — 라우팅 대상에서 빠지지만 기록은 유지됩니다.
- 보관: `status: "archived"` — 대시보드에서 숨깁니다. 파일은 삭제하지 않습니다.
- 두 변경 모두 사용자 승인 후 메인 에이전트가 처리합니다.
