"""差分取り込み：未取得の記事と、指定日以降に更新された記事だけを作り直す"""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/tmp/gen")
import gen
gen.OUT = "/home/claude/pictree-official-site/site"
SINCE = sys.argv[1] if len(sys.argv) > 1 else "2026-11-23T00:00:00"
idx = json.load(open("/tmp/gen/index.json", encoding="utf-8"))
have = {(i["type"], i["id"]) for i in idx}
todo, live = [], set()
for t in ["news", "season", "event"]:
    page = 1
    while True:
        u = f"{gen.SITE}/wp-json/wp/v2/{t}?per_page=100&page={page}&_fields=id,modified"
        try:
            b = json.loads(gen.get(u))
        except urllib.error.HTTPError:
            break
        if not b: break
        for p in b:
            live.add((t, p["id"]))
            if (t, p["id"]) not in have or p["modified"] >= SINCE:
                todo.append((t, p["id"]))
        page += 1
print("live", len(live), "todo", len(todo), "gone", len(have - live), flush=True)
byk = {(i["type"], i["id"]): i for i in idx}
for t, i in todo:
    m = gen.build(t, i)
    byk[(t, i)] = m
for k in have - live:
    print("gone:", byk[k]["path"]); byk.pop(k)
json.dump(list(byk.values()), open("/tmp/gen/index.json", "w"), ensure_ascii=False, indent=0)
print("index", len(byk))
