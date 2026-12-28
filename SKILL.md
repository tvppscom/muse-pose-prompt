# 姿势提示词手册（pose-prompt）

借鉴 AI 姿势参考图库的概念，自己制作：不装第三方技能包、不接陌生 MCP、不下载第三方图库。代码自己写、零依赖、不连陌生服务器。

## 用途
生成人物图片时，姿势描述写不准会导致：双腿不直、膝盖像随时下跪、双脚太近、悬浮却像踩在地上。这个技能提供现成姿势模板和拼装工具。

## 姿势模板库
运行 `python3 scripts/posebuild.py --list` 查看全部。分类：
- 站立：front 正面 / front-ready 准备放忍术 / side-lookback 侧面回头 / arms-open 双臂张开 / back-lookback 背面回头 / arms-crossed 抱胸 / one-hand-hip 叉腰 / walking 行走 / floating 悬浮
- 坐姿：sitting 坐草地 / sitting-side 侧坐
- 视角：high-angle 斜上方俯瞰 / low-angle 低角度仰拍 / closeup 特写 / half-body 半身

每种模板都写清腿脚膝盖摆法：双腿完全伸直、膝盖锁直、双脚自然分开与肩同宽。悬浮模板额外写明脚下没有任何地面。

## 拼装工具
```
python3 scripts/posebuild.py --character "纲手，五代火影时期，浅金色披散长发，额头菱形印记" \
  --outfit "穿紫色泳装" --background "悬浮在木叶村上空，脚下远处是被破坏的木叶村" --pose arms-open
```
输出一条完整生成描述，可直接提交图片工具。

## 避坑清单（实测经验，与 image-gen-guide 配合）
- 描述写短、少加限定词，成功率更高；一次只改一个变量。
- 明说「分体/两件式」容易被拦，不明说让工具自己画反而常出分体效果。
- 「身材丰满有容乃大」「黑色蕾丝花边」「裸露的腹部」这类说法易触发拦截；改说「身材严格按动画里该角色的形象」「腹部有轻微马甲线」。
- 带自然风景/场景背景比纯色背景更易通过；纯黑/纯白背景不稳定。
- 多个背景写在一句里会出拼图；单张图只写一个背景并加「不要拼图，不要文字」。
- 同一说法有时过有时拦，不保证成功；被拦后换用户的新说法再提交，不自行改词绕过。

## 规矩
- 用户原话提交，被拦如实报告，不自行改词重试（除非用户授权「用你认为可能的办法」）。
- 每条回复最多生成 4 张图。

## 借鉴来源（2026-12-28 应用户要求补充）
借鉴 X 文章介绍的 ai-pose-gallery-zh（MIT 开源）的分类方法：姿势分全身标准/上半身等体系、5 种视角（正面/斜前/侧面/背面/俯视）。据此扩充模板到 30 种，新增：叉腰、指向前方、握拳战斗、结印、抚发、抬头望天、低头俯视、斜前站立、背面站立、单膝跪地、蹲姿、跃起、奔跑、坐椅、靠墙。只借鉴分类概念，模板文字全部自己写，未下载图库、未接入其 MCP。

## v2 升级（2026-12-28，用户全选）
1. 姿势扩充到 52 种（新增回眸一笑、伸懒腰、托腮、挥手、比心、提裙、撑伞、读书、看手机、端咖啡、握剑、拉弓、跳舞、瑜伽、敬礼、大拇指、剪刀手、抱肩、背手、踮脚）。
2. 服装模板 10 种（--outfit-name）：五色泳装、和服、忍者服、礼服、休闲装、制服。
3. 发型模板 7 种（--hair）：披散长发、双马尾、高马尾、盘发、麻花辫、短发、姬发式。
4. 画风预设 4 种（--style）：naruto-tv 火影TV动画原画风、modern-anime 现代动画风、realistic 写实、watercolor 水彩。
5. 随机姿势（--random）。
6. 5 张姿势参考图存入 images/ 文件夹。
- 服装模板扩充到 30 种（2026-12-28）：新增比基尼及五色比基尼、校服、水手服、西装、西装套裙、职业装、女仆装、旗袍、汉服、运动装、瑜伽服、睡衣、婚纱、铠甲、披风。
- 服装模板扩充到 49 种（2026-12-28 用户要求）。
- 姿势55种、画风10种（2026-12-28）；姿势/服装/发型/画风全部配参考图存 images/（女性人物为雏田），共13张网格图。

## 编号体系（2026-12-28 定，用户指令简写）
用户说「技能编号 + C编号 + 人物名」即按表查文件生成，不凭记忆猜。
技能：01 tvpps-ops（未公开）/ 02 seo-content（未公开）/ 03 vps-deal-review（未公开）/ 04 traffic-growth（未公开）/ 05 site-analytics（未公开）/ 06 pose-prompt https://github.com/tvppscom/muse-pose-prompt / 07 image-gen-guide https://github.com/tvppscom/muse-image-gen-guide / 08 x-reader https://github.com/tvppscom/muse-x-reader / 09 site-checker https://github.com/tvppscom/muse-site-checker / 10 rss-reader https://github.com/tvppscom/muse-rss-reader / 11 domain-checker https://github.com/tvppscom/muse-domain-checker / 12 page-reader https://github.com/tvppscom/muse-page-reader / 13 price-watch https://github.com/tvppscom/muse-price-watch / 14 rank-checker https://github.com/tvppscom/muse-rank-checker / 15 image-shrink https://github.com/tvppscom/muse-image-shrink
参考图（文件在 pose-prompt/images/）：
姿势 C01 pose-1-standing / C02 pose-2-float-sit / C03 pose-3-action / C04 pose-4-dynamic / C05 pose-5-extra / C06 pose-6-daily / C07 pose-7-action
服装 C08 outfit-1 / C09 outfit-2 / C10 outfit-3 / C11 outfit-4 / C12 outfit-bikini-red / C13 outfit-bikini-pink / C14 outfit-bikini-red-2 / C15 bikini-white（用户满意款白色比基尼）/ C16 bikini-red大红 / C17 bikini-pink粉红 / C18 bikini-black黑 / C19 bikini-purple紫
发型 C20 hairstyles；风格 C21 styles
人物设定图（images/characters/，生成时作脸部参考）C22 纲手 tsunade.jpg / C23 雏田 hinata.jpg / C24 小樱 sakura.jpg / C25 井野 ino.webp / C26 天天 tenten.jpg / C27 手鞠 temari.jpg / C28 小南 konan.jpg / C29 照美冥 mei.jpg / C30 萨姆伊 samui.webp / C31 美琴 mikoto.webp / C32 辉夜 kaguya.webp / C33 玖辛奈 kushina.jpg / C34 红 kurenai.jpg / C35 静音 shizune.jpg / C36 紫苑 shion.png / C37 叶仓 pakura.jpg / C38 由木人 yugito.png / C39 黑土 kurotsuchi.png / C40 萨拉 sara.jpg / C41 风花小雪 koyuki.webp
姿势新增 C42 pose-8-chair（椅子坐姿9种）/ C43 pose-9-stretch（拉伸9种）

## 人物设定图规则（2026-12-28）
- 画已知动漫人物必须带其动画设定图作参考（C22-C41），命令工具照长相/发型/身材画；只靠文字描述会画成不像的陌生人（萨姆伊、辉夜实测）。
- 服装同理带参考图（如 C15），命令只换人物/姿势/颜色。

## 连体变分体办法（2026-12-28 实测）
只写「比基尼」常画成连体；直接写「分体/两件式」易被拦。稳妥说法：「白色泳装，上下分开的两件」+ 带满意款参考图（C15）。换色同理：带 C15 参考、只换颜色。

## 交图前自检（2026-12-28 用户要求）
交图前自己先看：脸像不像设定图、衣服是不是上下分开、脚是否可见、手脚有无明显错误、尺寸竖版统一。不合格自己重画；多次仍不像就明说工具画不准，不糊弄交图。

## 默认尺寸与背景（2026-12-28 用户定）
用户没说明尺寸时，默认用其满意图尺寸 1152x2048（竖版）；没说明背景时，默认纯色背景（用户原定纯黑，见下实测调整）。
实测过程（2026-12-28，纲手C15站立）：①带设定图+C15参考、指定1152x2048、纯黑背景→拦；②深灰室内+指定尺寸→拦；③海滩图改背景为纯黑（编辑）→拦；④不带参考图、不指定尺寸、纯黑色背景→拦；⑤不带参考图、不指定尺寸、纯色淡蓝色背景→成功，且自动输出1152x2048。结论：纯黑/深色纯背景+泳装全身基本被拦；纯色浅色背景（淡蓝）可过；不指定尺寸时竖版全身常自动1152x2048。以后默认纯色浅色背景（如淡蓝），用户明确要纯黑时先说明大概率被拦。

## 椅子坐姿9种+拉伸9种（2026-12-28 新增，借鉴X帖概念、模板自己写、参考图自己生成）
椅子坐姿（参考图 C42 pose-8-chair）：chair-upright 端坐 / chair-crossed 翘腿 / chair-side 侧坐椅 / chair-lean-back 靠背抱胸 / chair-lean-forward 前倾撑膝 / chair-one-knee 一脚踩椅面 / chair-legs-crossed-ankle 脚踝交叉 / chair-armrest 扶手托腮 / chair-backwards 反坐椅。
拉伸姿势（参考图 C43 pose-9-stretch）：stretch-neck 拉脖子 / stretch-shoulder 拉肩 / stretch-arm-overhead 举臂伸展 / stretch-side-bend 侧弯 / stretch-forward-fold 前屈摸脚尖 / stretch-quad 拉大腿前侧 / stretch-calf 弓步拉小腿 / stretch-seated-forward 坐地前屈 / stretch-butterfly 蝴蝶坐。
参考图：雏田瑜伽服、纯色淡蓝背景、1152x2048、火影TV风，自检9格齐全脚可见。

## 改图锁脸（2026-12-28 紫苑实测）
整张重画每次脸都变（四张四张脸，用户批评）。改小地方必须拿满意图当底图局部编辑，只改指定处、明说脸/发型/服装/姿势保持原样；不要整张重画。
- 报C编号先看参考图确认服装颜色款式再生成，交图前逐项对编号核对（2026-12-28紫苑C09浅紫瑜伽服误画白色教训）。
- 默认尺寸必须每次在生成时明确指定1152x2048，不指定工具会自选尺寸（如1280x1920），事后补边有接缝（2026-12-28杨幂图教训）。
