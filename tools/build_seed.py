"""agents/ 폴더의 규칙 파일을 사업제작소 앱의 저장소(db) 시드 데이터로 묶습니다.

사용법:  python tools/build_seed.py
결과:    dashboard/seed.json  ({"agents": {id: doc}, "common": "AGENTS.md 본문"})
앱에 처음 데이터를 넣을 때 Claude가 이 파일을 읽어 agents/<id>, settings/common 문서로 씁니다.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENTS = ROOT / "agents"


def section(md: str, number: int) -> list[str]:
    m = re.search(rf"^## {number}\. .*?$(.*?)(?=^## |\Z)", md, re.S | re.M)
    if not m:
        return []
    items = []
    for line in m.group(1).splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(re.sub(r"^- (\[ \] )?", "", line))
    return [i for i in items if "AGENTS.md" not in i]


def main() -> None:
    registry = json.loads((AGENTS / "registry.json").read_text(encoding="utf-8"))
    nos = {a["id"]: a.get("no") for a in registry["agents"]}
    out = {}
    for d in sorted(p for p in AGENTS.iterdir() if p.is_dir() and not p.name.startswith("_")):
        m = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
        rules = (d / m.get("rules_file", "orchestrator_rules.md")).read_text(encoding="utf-8")
        doc = {
            "id": m["id"], "no": nos.get(m["id"]) or "", "name": m["name"], "role": m["role"],
            "status": m["status"], "version": m["version"], "goal": m["goal"], "theme": m["theme"],
            "rules": rules, "createdAt": 0, "updatedAt": 0,
        }
        if m["role"] == "sub_agent":
            doc.update({
                "triggers": m["routing"]["triggers"],
                "routeRule": m["routing"].get("rule", ""),
                "approvals": m["permissions"]["requires_approval"],
                "done": section(rules, 4),
                "forbid": section(rules, 5),
                "tools": m["permissions"]["tools"],
                "teams": [
                    {"id": t["id"], "name": t["name"], "input": t["input"], "output": t["output"],
                     "prompt": (d / t["prompt"]).read_text(encoding="utf-8")}
                    for t in m["teams"]
                ],
            })
        else:
            doc["teams"] = []
        out[m["id"]] = doc
    seed = {"agents": out, "common": (ROOT / "AGENTS.md").read_text(encoding="utf-8")}
    path = ROOT / "dashboard" / "seed.json"
    path.write_text(json.dumps(seed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{path.relative_to(ROOT)}: 에이전트 {len(out)}개")


if __name__ == "__main__":
    main()
