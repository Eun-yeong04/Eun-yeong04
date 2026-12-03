# runs/ — 실행 기록

에이전트가 실행될 때마다 자동으로 만들어지는 폴더입니다. 클로드 세션이 끝나도 상태와 이력이 남도록 파일로 보관합니다(기획서 3.2).

```
runs/<run_id>/                     ← run_id 형식: YYYY-MM-DD-NNN
  status.json                      ← 태스크별 상태 (queued / running / waiting_approval / completed / failed)
  decisions.log                    ← 메인 에이전트의 배분·재작업·규칙 수정 이력
  approvals/<번호>.md               ← 승인 요청서와 사용자의 승인/반려 결과
  <agent_id>/<team_id>/input/      ← 팀이 받은 인계서
  <agent_id>/<team_id>/output/     ← 팀 산출물
```

`status.json` 예시:

```json
{
  "run_id": "2026-12-03-001",
  "goal": "신상품 연계 쇼츠·SNS 캠페인",
  "tasks": [
    { "id": "t1", "agent": "online-shop", "team": "sourcing-planning", "status": "completed", "retries": 0 },
    { "id": "t2", "agent": "youtube-shorts", "team": "script-copy", "status": "running", "retries": 1, "depends_on": ["t1"] }
  ]
}
```

실제 실행 기록은 개인정보·비밀값이 섞일 수 있으므로 저장소에 올리지 않습니다(`.gitignore` 참고).
