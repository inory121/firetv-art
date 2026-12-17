# Fire TV 2026 · 无字 key art 数据源

这个仓库同时承担两件事：

1. **图片托管**：`art_169/` 下的 1280×720 无字剧照，经 jsDelivr 变成可直接下载的 URL；
2. **数据源**：`resource_movie.json` / `resource_series.json` 就是 Launcher Studio
   「添加 API 资源」要填的 **API URL**（格式遵循官方 `resource-json.html` v1.0）。

## 一、推到 GitHub（public 仓库）

```bash
git init
git add .
git commit -m "firetv 2026 art + resource json"
git branch -M main
git remote add origin https://github.com/<你的账号>/<仓库名>.git
git push -u origin main
```

> 必须是 **public** 仓库，jsDelivr 才能匿名读取。

## 二、把图片前缀写进 JSON

推送后在本地这个目录执行一次（把地址换成你的）：

```bash
python set_base.py https://cdn.jsdelivr.net/gh/<你的账号>/<仓库名>@main
git add -A && git commit -m "set cdn base" && git push
```

Windows 上没有 python 的话，用编辑器全局替换 `__BASE__` 为同一前缀即可。

## 三、在后台添加两个 API 资源

资源中心 → **添加 API 资源**：

| 类别 | API URL |
|---|---|
| 电影 | `https://cdn.jsdelivr.net/gh/<账号>/<仓库名>@main/resource_movie.json` |
| 电视剧 | `https://cdn.jsdelivr.net/gh/<账号>/<仓库名>@main/resource_series.json` |

保存后点「同步节目」，再在「图片下载进度」里等图标抓取完成
（后台会异步下载到它自己的 `/media/movie/`、`/media/series/`）。

## 四、注意

- 新建仓库/新文件在 jsDelivr 上有几分钟缓存延迟；改完 JSON 若没生效，可加 `?v=2` 或等一会儿；
- 测试站每个数据源只导入**前 200 条**（本包 44+44，未触顶）；
- `uri` 字段放的是各平台节目页地址（Netflix/Disney+ 等），跳转参数的确切字段名官方文档标注「尚待确认」，
  如后台支持会自动保留在原始条目里；
- 只想留 16:9 一版图片的话，可以把 `art/`（1440×750 原图）整个删掉，JSON 里引用的是 `art_169/`。
