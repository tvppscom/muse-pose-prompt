# pose-prompt — 姿势提示词手册

在线工具箱：https://www.tvpps.com （200多款免费在线工具，无需注册）

AI 画人物时姿势总不对？本技能提供 55 种姿势模板、49 种服装模板、7 种发型模板、10 种画风预设和拼装工具，一条命令拼出完整生成描述。附 16 张参考图（images/ 文件夹），看图选姿势服装。借鉴公开姿势库的分类方法，模板文字全部原创，零依赖、无网络。

## 用法
```
python3 scripts/posebuild.py --list
python3 scripts/posebuild.py --character "日向雏田，20岁" --outfit-name bikini-red --pose front --style modern-anime
python3 scripts/posebuild.py --character "纲手" --random
```

作者的其它项目：博客 https://blog.tvpps.com
推广链接：[RackNerd 便宜 VPS](https://my.racknerd.com/aff.php?aff=5534&pid=952) — 这是作者的推广（AFF）链接：通过它购买，作者可能获得佣金，你的购买价格不变。不想用推广链接，可自行搜索 RackNerd 官网购买。

在线工具箱：https://www.tvpps.com

仓库地址：https://github.com/tvppscom/muse-pose-prompt

## 2026-12-31 更新

- 主手册瘦身、554张参考图索引更新、只用原话模式、A/B/C/D失败分类；历史与旧编号移到 references/历史与明细.md。
- 新增离线自检：`python3 tests/test_offline.py`（不联网）。
