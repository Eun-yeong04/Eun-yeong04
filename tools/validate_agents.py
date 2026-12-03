"""에이전트 정의 검증기.

사용법:  python tools/validate_agents.py
- agents/<id>/manifest.json 을 스키마로 검증 (jsonschema 설치 시)
- 폴더명 = id, 팀 프롬프트 파일 존재, 팀 연결(next) 순서, registry.json 일치 여부 확인
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENTS = ROOT / "agents"
SKIP = {"_schema", "_template", "main-orchestrator"}


def main() -> int:
    errors = []
    schema = json.loads((AGENTS / "_schema" / "manifest.schema.json").read_text(encoding="utf-8"))
    try:
        import jsonschema
        validator = jsonschema.Draft202012Validator(schema)
    except ImportError:
        validator = None
        print("(참고) jsonschema 미설치: 스키마 검증은 건너뛰고 구조 검사만 합니다.")

    registry = json.loads((AGENTS / "registry.json").read_text(encoding="utf-8"))
    registered = {a["id"]: a for a in registry["agents"]}

    for d in sorted(p for p in AGENTS.iterdir() if p.is_dir() and p.name not in SKIP):
        m_path = d / "manifest.json"
        if not m_path.exists():
            errors.append(f"{d.name}: manifest.json 없음")
            continue
        m = json.loads(m_path.read_text(encoding="utf-8"))
        if validator:
            for e in validator.iter_errors(m):
                errors.append(f"{d.name}: 스키마 오류 {list(e.path)} — {e.message}")
        if m.get("id") != d.name:
            errors.append(f"{d.name}: 폴더명과 id({m.get('id')}) 불일치")
        if not (d / m.get("rules_file", "orchestrator_rules.md")).exists():
            errors.append(f"{d.name}: orchestrator_rules.md 없음")
        teams = m.get("teams", [])
        ids = [t["id"] for t in teams]
        for i, t in enumerate(teams):
            if not (d / t["prompt"]).exists():
                errors.append(f"{d.name}/{t['id']}: prompt 파일 없음 ({t['prompt']})")
            expected = ids[i + 1] if i + 1 < len(ids) else None
            if t.get("next") != expected:
                errors.append(f"{d.name}/{t['id']}: next 는 {expected!r} 이어야 함 (현재 {t.get('next')!r})")
        status = m.get("status")
        if status == "active" and m["id"] not in registered:
            errors.append(f"{d.name}: active 인데 registry.json 에 없음")
        if status != "active" and m["id"] in registered:
            errors.append(f"{d.name}: {status} 인데 registry.json 에 등록됨")

    for rid, r in registered.items():
        if not (ROOT / r["path"]).is_dir():
            errors.append(f"registry: {rid} 경로 {r['path']} 없음")

    if errors:
        print("검증 실패:")
        for e in errors:
            print(" -", e)
        return 1
    print(f"검증 통과: 서브에이전트 {len([a for a in registered.values() if a['role'] == 'sub_agent'])}개, 레지스트리 정상")
    return 0


if __name__ == "__main__":
    sys.exit(main())
