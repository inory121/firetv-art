"""把 JSON 里的 __BASE__ 换成你的 jsDelivr 前缀。

用法：
    python set_base.py https://cdn.jsdelivr.net/gh/<你的账号>/<仓库名>@main
"""
import json
import sys

base = sys.argv[1].rstrip("/")
for name in ("resource_movie.json", "resource_series.json"):
    d = json.load(open(name, encoding="utf-8"))
    for it in d["data"]:
        it["icon"] = it["icon"].replace("__BASE__", base)
    json.dump(d, open(name, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, "->", len(d["data"]), "条，icon 前缀", base)
