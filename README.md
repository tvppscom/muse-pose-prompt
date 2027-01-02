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

## Muse 邀请码（新用户 48 小时内）

刚注册 Muse 的朋友注意：邀请码要在注册后 48 小时内兑换，入口是 Muse App「设置 > Redeem referral code」，或网页版「Settings > General > Usage > Redeem invite code」。

作者的邀请码：**`5UKIIR`**。披露：这是作者本人的邀请码，按 Muse 邀请页当前条款，兑换成功时双方都有词元奖励；奖励数和剩余名额以邀请页显示为准，填不了说明名额已用完或已过 48 小时。

New to Muse? Redeem an invite code within 48 hours of joining (App: Settings > Redeem referral code). My code: **`5UKIIR`** — disclosure: this is my own code, and under Muse's current invite terms both sides get bonus tokens when redemption succeeds.

## 2026-12-31 更新

- 主手册瘦身、554张参考图索引更新、只用原话模式、A/B/C/D失败分类；历史与旧编号移到 references/历史与明细.md。
- 新增离线自检：`python3 tests/test_offline.py`（不联网）。

## 2027-01-02 更新

- 人物扩充原创26–29共4人12张（rw190–201，大屁股大奶子，避开已有原创01–25发色服装组合）；参考图共566张、人物67人（原创29人87张+动漫38人114张），索引同步更新。
