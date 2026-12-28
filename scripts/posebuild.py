#!/usr/bin/env python3
"""姿势提示词拼装工具：人物+服装+背景+姿势 -> 完整生成描述。零依赖。"""
import argparse, random, sys

POSES = {
 # 站立
 "front": "正面全身，双手垂在身体两侧，双腿完全伸直，膝盖锁直，双脚自然分开与肩同宽",
 "front-ready": "正面全身，双手垂在两侧像准备放忍术，双腿完全伸直，膝盖锁直，双脚自然分开与肩同宽",
 "side-lookback": "侧面站立回头看向镜头，双腿完全伸直，膝盖锁直，双脚自然分开",
 "arms-open": "正面朝向镜头，双臂向两侧张开放大招，双腿完全伸直，膝盖锁直，双脚自然分开与肩同宽",
 "back-lookback": "背对镜头回头看，双腿完全伸直，膝盖锁直，双脚自然分开",
 "arms-crossed": "正面全身，双臂抱胸，双腿完全伸直，膝盖锁直，双脚自然分开与肩同宽",
 "one-hand-hip": "正面全身，一手叉腰一手垂下，双腿完全伸直，膝盖锁直，双脚自然分开",
 "walking": "向前行走中，一脚在前一脚在后，膝盖自然伸直，步态从容",
 "floating": "悬浮在空中，身体竖直，双腿完全伸直，膝盖锁直，双脚自然分开，脚下没有任何地面",
 # 坐姿
 "sitting": "坐在草地上，双腿自然伸直向前，膝盖伸直，双手撑在身侧",
 "sitting-side": "侧坐在地面，双腿并拢伸向一侧，膝盖伸直",
 # 视角
 "high-angle": "斜上方俯瞰角度拍摄，双腿完全伸直，膝盖锁直，双脚自然分开",
 "low-angle": "低角度仰拍，人物显得高大，双腿完全伸直，膝盖锁直",
 "hands-on-hips": "正面全身，双手叉腰，双腿完全伸直，膝盖锁直，双脚自然分开与肩同宽",
 "pointing": "正面全身，一手指向前方，另一手垂下，双腿完全伸直，膝盖锁直",
 "fist-ready": "正面全身，双手握拳摆出战斗姿态，双腿完全伸直，膝盖锁直，双脚自然分开",
 "seal-hands": "正面全身，双手在胸前结印，双腿完全伸直，膝盖锁直，双脚自然分开",
 "hair-touch": "正面全身，一手轻抚头发，另一手垂下，双腿完全伸直，膝盖锁直",
 "looking-up": "正面全身，抬头望向天空，双手垂在两侧，双腿完全伸直，膝盖锁直",
 "looking-down": "正面全身，低头俯视下方，双手垂在两侧，双腿完全伸直，膝盖锁直",
 "three-quarter": "斜前方站立，身体微侧，脸朝向镜头，双腿完全伸直，膝盖锁直，双脚自然分开",
 "back-view": "背面全身站立，双手垂在两侧，双腿完全伸直，膝盖锁直，双脚自然分开",
 "kneeling-one": "单膝跪地，另一脚踩地，上身挺直",
 "crouching": "蹲姿，双脚踩地，膝盖弯曲，双手搭在膝盖上",
 "jumping": "跃起在空中，双臂展开，双腿伸直，脚下没有任何地面",
 "running": "向前奔跑中，手臂摆动，双腿迈开",
 "sitting-chair": "坐在椅子上，双腿并拢，膝盖弯曲90度，双脚踩地",
 "leaning": "侧身靠墙站立，双臂抱胸，双腿完全伸直，膝盖锁直",
 "meditating": "盘腿打坐，双手放在膝盖上，上身挺直",
 "lying-side": "侧卧在地面，一手撑头，双腿伸直",
 "smile-back": "回眸一笑，身体微侧，脸朝向镜头，双腿完全伸直，膝盖锁直",
 "stretch": "伸懒腰，双臂向上伸展，双腿完全伸直，膝盖锁直",
 "chin-rest": "一手托腮思考，另一手抱胸，双腿完全伸直，膝盖锁直",
 "waving": "一手挥手打招呼，另一手垂下，双腿完全伸直，膝盖锁直",
 "heart-hands": "双手在胸前比心，双腿完全伸直，膝盖锁直，双脚自然分开",
 "skirt-lift": "双手轻提裙摆，微微低头，双腿完全伸直，膝盖锁直",
 "umbrella": "一手撑伞，另一手垂下，双腿完全伸直，膝盖锁直",
 "reading": "双手捧着书低头阅读，双腿完全伸直，膝盖锁直",
 "phone": "一手拿手机看屏幕，另一手垂下，双腿完全伸直，膝盖锁直",
 "coffee": "一手端咖啡杯，另一手抱胸，双腿完全伸直，膝盖锁直",
 "sword": "双手握剑竖在身前，双腿完全伸直，膝盖锁直，双脚自然分开",
 "bow-archery": "拉弓射箭姿态，侧身站立，双腿完全伸直，膝盖锁直",
 "dancing": "跳舞姿态，一臂上举一臂展开，单脚点地",
 "yoga": "瑜伽站立平衡姿态，单脚站立，另一腿弯曲，双手合十",
 "salute": "敬礼姿态，身体挺直，双腿完全伸直，膝盖锁直，双脚并拢",
 "thumbs-up": "一手竖大拇指，另一手叉腰，双腿完全伸直，膝盖锁直",
 "peace-sign": "一手比剪刀手，另一手垂下，双腿完全伸直，膝盖锁直",
 "hugging-self": "双臂抱住自己肩膀，双腿完全伸直，膝盖锁直",
 "hands-behind": "双手背在身后，身体挺直，双腿完全伸直，膝盖锁直",
 "tiptoe": "踮起脚尖站立，双臂微微展开，双腿完全伸直，膝盖锁直",
 "flying-kick": "飞踢姿态，一腿踢出，身体腾空",
 "punching": "出拳攻击姿态，一拳挥出，身体前倾",
 "defending": "双臂交叉格挡防御姿态，双腿完全伸直，膝盖锁直",
 # 椅子坐姿9种（2026-12-28 新增，借鉴X帖概念自己写）
 "chair-upright": "端坐在椅子上，上身挺直，双腿并拢膝盖弯曲90度，双脚平踩地面，双手放在膝盖上",
 "chair-crossed": "坐在椅子上，一条腿搭在另一条腿上翘起，双手扶着椅子扶手，上身挺直",
 "chair-side": "侧坐在椅子上，身体转向一侧，双腿并拢伸向侧面，双手撑在椅面上",
 "chair-lean-back": "坐在椅子上后背靠着椅背，双臂抱胸，双腿伸直向前脚跟点地",
 "chair-lean-forward": "坐在椅子前沿，上身前倾，手肘撑在膝盖上，双手交握",
 "chair-one-knee": "坐在椅子上，一只脚踩在椅面上膝盖立起，另一脚踩地，一手搭在立起的膝盖上",
 "chair-legs-crossed-ankle": "坐在椅子上，双腿在脚踝处交叉，双手放在大腿上，上身挺直",
 "chair-armrest": "坐在椅子上，一手肘撑在扶手上托腮，另一手放在大腿上，双腿并拢踩地",
 "chair-backwards": "反坐在椅子上，胸口靠着椅背，双臂搭在椅背上，双腿分开踩地",
 # 拉伸姿势9种（2026-12-28 新增，借鉴X帖概念自己写）
 "stretch-neck": "站立拉伸脖子，一手扶头轻轻侧倾，另一手垂下，双腿完全伸直膝盖锁直",
 "stretch-shoulder": "站立拉伸肩膀，一臂横过胸前另一手按住手肘，双腿完全伸直膝盖锁直",
 "stretch-arm-overhead": "站立双臂举过头顶十指交握向上伸展，踮起脚尖，身体拉长",
 "stretch-side-bend": "站立侧弯拉伸，一臂举过头向侧面弯腰，另一手扶大腿，双腿完全伸直",
 "stretch-forward-fold": "站立前屈拉伸，上身向下弯双手摸向脚尖，双腿完全伸直膝盖锁直",
 "stretch-quad": "单脚站立拉伸大腿前侧，一手抓住同侧脚踝向后拉，另一臂平举保持平衡",
 "stretch-calf": "弓步拉伸小腿，前腿弯曲后腿伸直脚跟踩地，双手扶在前腿膝盖上",
 "stretch-seated-forward": "坐在地面双腿伸直并拢，上身前倾双手摸向脚尖，膝盖伸直",
 "stretch-butterfly": "坐在地面双脚脚掌相对膝盖向两侧打开，双手握住脚尖，上身挺直",
 "closeup": "面部和肩部特写",
 "half-body": "半身像，腰部以上入镜",
}


OUTFITS = {
 "swimsuit-purple": "穿紫色泳装", "swimsuit-white": "穿白色泳装",
 "swimsuit-black": "穿黑色泳装", "swimsuit-red": "穿大红色泳装",
 "swimsuit-pink": "穿粉色泳装", "kimono": "穿和服",
 "ninja": "穿忍者服", "dress": "穿礼服长裙",
 "bikini": "穿比基尼泳装", "bikini-purple": "穿紫色比基尼泳装",
 "bikini-white": "穿白色比基尼泳装", "bikini-black": "穿黑色比基尼泳装",
 "bikini-red": "穿大红色比基尼泳装", "bikini-pink": "穿粉色比基尼泳装",
 "school-uniform": "穿校服", "sailor-uniform": "穿水手服校服",
 "suit": "穿西装", "suit-skirt": "穿西装套裙",
 "office": "穿职业装", "maid": "穿女仆装",
 "qipao": "穿旗袍", "hanfu": "穿汉服",
 "sportswear": "穿运动装", "yoga-wear": "穿瑜伽服",
 "pajamas": "穿睡衣", "wedding-dress": "穿婚纱",
 "armor": "穿铠甲", "cloak": "穿披风",
 "tshirt-jeans": "穿T恤牛仔裤", "hoodie": "穿连帽卫衣", "sweater": "穿毛衣", "coat": "穿大衣", "leather-jacket": "穿皮夹克", "denim-jacket": "穿牛仔外套", "shorts": "穿短裤", "mini-skirt": "穿短裙", "long-skirt": "穿长裙", "evening-gown": "穿晚礼服", "cocktail-dress": "穿小礼服", "cheongsam-modern": "穿改良旗袍", "lolita": "穿洛丽塔裙", "gothic": "穿哥特风服装", "punk": "穿朋克风服装", "streetwear": "穿街头潮服", "doctor": "穿白大褂", "nurse": "穿护士服", "police": "穿警服",
 "casual": "穿日常休闲装", "uniform": "穿制服",
}
HAIRSTYLES = {
 "long-loose": "披散长发", "twin-tails": "双马尾",
 "ponytail": "高马尾", "bun": "盘发", "braid": "麻花辫",
 "short": "短发", "hime": "姬发式长发齐刘海",
}
STYLES = {
 "naruto-tv": "火影忍者TV动画原画风格，平涂上色，粗线条",
 "modern-anime": "现代动画风，干净线条，柔和上色",
 "realistic": "写实人像风格", "watercolor": "水彩插画风",
 "oil-painting": "油画风格", "pixel-art": "像素画风格",
 "chibi": "Q版可爱风格", "ink-wash": "水墨画风格",
 "cyberpunk": "赛博朋克风格", "ghibli": "吉卜力动画风格",
}

def main():
    p = argparse.ArgumentParser(description="拼装图片生成描述")
    p.add_argument("--list", action="store_true", help="列出全部姿势")
    p.add_argument("--character", default="", help="人物描述")
    p.add_argument("--outfit", default="", help="服装描述")
    p.add_argument("--background", default="", help="背景描述")
    p.add_argument("--pose", default="front", help="姿势名，见 --list")
    p.add_argument("--style", default="modern-anime", help="画风名，见 --list")
    p.add_argument("--outfit-name", default="", help="服装模板名，见 --list")
    p.add_argument("--hair", default="", help="发型模板名，见 --list")
    p.add_argument("--random", action="store_true", help="随机抽一个姿势")
    a = p.parse_args()
    if a.list:
        print("姿势:"); [print(f"  {k}: {v}") for k, v in POSES.items()]
        print("服装:"); [print(f"  {k}: {v}") for k, v in OUTFITS.items()]
        print("发型:"); [print(f"  {k}: {v}") for k, v in HAIRSTYLES.items()]
        print("画风:"); [print(f"  {k}: {v}") for k, v in STYLES.items()]
        return
    if a.random:
        a.pose = random.choice(list(POSES))
        print(f"[随机姿势: {a.pose}]", file=sys.stderr)
    if a.pose not in POSES:
        print(f"未知姿势 {a.pose}，用 --list 查看", file=sys.stderr); sys.exit(1)
    parts = ["单张动画插图"]
    if a.character: parts.append(a.character)
    if a.hair in HAIRSTYLES: parts.append(HAIRSTYLES[a.hair])
    if a.outfit_name in OUTFITS: parts.append(OUTFITS[a.outfit_name])
    if a.outfit: parts.append(a.outfit)
    if a.background: parts.append(a.background)
    parts.append(POSES[a.pose])
    parts.append(STYLES.get(a.style, a.style))
    parts.append("不要拼图，不要文字")
    print("。".join(parts) + "。")

if __name__ == "__main__":
    main()
