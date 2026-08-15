# -*- coding: utf-8 -*-
"""生成 dsh-system-notify 插件的小红书风格图文卡片（1080x1440）"""
from PIL import Image, ImageDraw, ImageFont

FONT_BOLD = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_REG = "/System/Library/Fonts/Hiragino Sans GB.ttc"

def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)

# 配色（小红书风格 + DeepSeek 紫色）
PURPLE   = (124, 58, 237)
PURPLE_DK= (91, 33, 182)
PINK     = (255, 36, 66)
RED      = (255, 36, 66)
TEAL     = (11, 191, 143)
YELLOW   = (245, 158, 11)
DARK     = (26, 26, 26)
GRAY     = (102, 102, 102)
GRAY_LT  = (153, 153, 153)
WHITE    = (255, 255, 255)
PURPLE_BG= (245, 243, 255)
PURPLE_DEEP=(237, 233, 254)
PINK_BG  = (255, 245, 247)

W, H = 1080, 1440
M = 72  # 边距

def new_card(top, bottom):
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        c = tuple(int(top[i] + (bottom[i]-top[i])*t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img, d

def rr(d, box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def badge(d, xy, text, bg, fg=WHITE, size=28):
    f = font(size, True)
    tb = d.textbbox((0, 0), text, font=f)
    tw, th = tb[2]-tb[0], tb[3]-tb[1]
    px, h = 26, th + 20
    x, y = xy
    rr(d, (x, y, x+tw+px*2, y+h), radius=h//2, fill=bg)
    d.text((x+px, y+(h-th)//2 - tb[1]), text, font=f, fill=fg)
    return y + h

def wrap(text, f, maxw):
    lines, cur = [], ""
    for ch in text:
        t = cur + ch
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = ch
    if cur: lines.append(cur)
    return lines

def point(d, y, dotcolor, bold, rest, size=32):
    d.ellipse((M, y+14, M+18, y+32), fill=dotcolor)
    fx = M + 40
    fb = font(size, True)
    d.text((fx, y), bold, font=fb, fill=DARK)
    wb = d.textlength(bold, font=fb)
    fr = font(size, False)
    maxw = W - M - fx - wb - 10
    lines = wrap(rest, fr, maxw)
    yy = y
    for i, ln in enumerate(lines):
        d.text((fx + (wb if i == 0 else 0), yy), ln, font=fr, fill=(70, 60, 70))
        yy += size + 10
    return max(yy, y+52) + 8

# 全局 d 用于 textlength 测量
d = ImageDraw.Draw(Image.new("RGB", (10, 10)))

# ============ 卡片1：封面 ============
img, d = new_card(PURPLE_BG, WHITE)
x = M
y = 84
y = badge(d, (x, y), "DSH 插件推荐", PURPLE) + 42

f = font(76, True)
d.text((x, y), "DSH 终于会", font=f, fill=DARK); y += 92
d.text((x, y), "「叫醒」我了", font=f, fill=PURPLE); y += 100

f = font(30, False)
d.text((x, y), "任务跑完 / 需要审批时", font=f, fill=GRAY); y += 44
d.text((x, y), "macOS 系统通知 + 提示音自动提醒", font=f, fill=GRAY); y += 66

# 大图标区：铃铛
rr(d, (x, y, x+936, y+240), radius=28, fill=PURPLE_DEEP)
f = font(90, True)
d.text((x+936//2, y+120), "🔔", font=f, fill=PURPLE, anchor="mm")
y += 240 + 50

# 三个核心点
def big_point(d, y, num, text, bg):
    rr(d, (x, y, x+936, y+110), radius=20, fill=WHITE, outline=(230, 225, 245), width=2)
    d.ellipse((x+34, y+32, x+78, y+76), fill=bg)
    f = font(30, True)
    d.text((x+56, y+54), num, font=f, fill=WHITE, anchor="mm")
    f = font(32, True)
    d.text((x+110, y+54), text, font=f, fill=DARK, anchor="lm")
    return y + 110 + 20

y = big_point(d, y, "1", "任务完成，自动提醒", PURPLE)
y = big_point(d, y, "2", "需要审批，弹窗提示", RED)
y = big_point(d, y, "3", "自带系统提示音", TEAL)
y += 30

# 结论框
rr(d, (x, y, W-M, y+170), radius=24, fill=PURPLE_DEEP)
f = font(31, False)
d.text((x+30, y+24), "以后挂机跑任务，不用一直盯着屏幕了。", font=f, fill=(70, 60, 80))
d.text((x+30, y+24+44), "任务一结束，通知和声音马上告诉你。", font=f, fill=(70, 60, 80))
d.text((x+30, y+24+88), "✨", font=font(40, True), fill=PURPLE)

img.save("xhs-images/cover.png")

# ============ 卡片2：功能详解 ============
img, d = new_card(PINK_BG, WHITE)
x = M
y = 84
y = badge(d, (x, y), "功能详解", RED) + 42

f = font(58, True)
d.text((x, y), "两大场景", font=f, fill=DARK); y += 74
d.text((x, y), "自动提醒你", font=f, fill=DARK); y += 84

def scene_box(d, y, tag, tag_bg, title, desc_lines, sound):
    box_h = 260
    rr(d, (x, y, W-M, y+box_h), radius=24, fill=WHITE, outline=(240, 232, 232), width=2)
    # 标签
    f = font(26, True)
    tb = d.textbbox((0,0), tag, font=f)
    tw, th = tb[2]-tb[0], tb[3]-tb[1]
    rr(d, (x+30, y+26, x+30+tw+32, y+26+th+18), radius=(th+18)//2, fill=tag_bg)
    d.text((x+30+16, y+26+9-tb[1]), tag, font=f, fill=WHITE)
    # 标题
    f = font(40, True)
    d.text((x+30, y+66), title, font=f, fill=DARK)
    # 描述
    f = font(28, False)
    yy = y + 118
    for ln in desc_lines:
        d.text((x+30, yy), ln, font=f, fill=GRAY)
        yy += 40
    # 声音
    f = font(26, False)
    d.text((x+30, y+box_h-36), sound, font=f, fill=PURPLE)
    return y + box_h + 24

y = scene_box(d, y, "场景 1", PURPLE, "任务结束",
    ["Agent 从「运行」回到「空闲」时，", "自动发送通知：DSH 任务完成"],
    "🔊 声音：Glass（默认）")
y = scene_box(d, y, "场景 2", RED, "需要审批",
    ["Agent 请求执行某个操作时，", "自动发送通知：DSH 需要操作"],
    "🔊 声音：Ping（默认）")
y += 26

# 声音可选列表
rr(d, (x, y, W-M, y+210), radius=24, fill=WHITE, outline=(240, 232, 232), width=2)
f = font(30, True)
d.text((x+30, y+24), "可选提示音", font=f, fill=DARK)
f = font(26, False)
sounds = "Glass · Ping · Pop · Purr · Sosumi\nSubmarine · Tink · Basso · Blow\nBottle · Frog · Funk · Hero · Morse"
yy = y + 70
for ln in sounds.split("\n"):
    d.text((x+30, yy), ln, font=f, fill=GRAY)
    yy += 40

img.save("xhs-images/features.png")

# ============ 卡片3：设计亮点 ============
img, d = new_card((243, 251, 248), WHITE)
x = M
y = 84
y = badge(d, (x, y), "设计亮点", TEAL) + 42

f = font(58, True)
d.text((x, y), "小而美", font=f, fill=DARK); y += 74
d.text((x, y), "不打扰", font=f, fill=DARK); y += 84

def hi_point(d, y, dotcolor, bold, rest):
    d.ellipse((x, y+15, x+18, y+33), fill=dotcolor)
    fx = x + 40
    fb = font(33, True)
    d.text((fx, y), bold, font=fb, fill=DARK)
    wb = d.textlength(bold, font=fb)
    fr = font(33, False)
    d.text((fx+wb, y), rest, font=fr, fill=(60, 70, 66))
    return y + 62

y = hi_point(d, y, TEAL, "去重提醒：", "只在「运行→空闲」时通知一次，不重复打扰")
y = hi_point(d, y, TEAL, "异步不阻塞：", "通知后台发送，绝不拖慢任务")
y = hi_point(d, y, TEAL, "防注入：", "特殊字符自动转义，安全可靠")
y = hi_point(d, y, TEAL, "MIT 开源：", "代码全开放，可自由修改分发")
y += 40

# 安装框
rr(d, (x, y, W-M, y+230), radius=24, fill=(233, 250, 244))
f = font(30, True)
d.text((x+30, y+24), "一键安装", font=f, fill=TEAL)
f = font(24, False)
code = "dsh plugin --profile web add\nlink:/path/to/dsh-system-notify"
yy = y + 72
for ln in code.split("\n"):
    d.text((x+30, yy), ln, font=f, fill=(40, 80, 68))
    yy += 38
y += 230 + 40

# 底部话题
f = font(28, True)
tag = "#DeepSeekHarness #DSH插件 #效率工具"
wt = d.textlength(tag, font=f)
d.text(((W-wt)//2, y), tag, font=f, fill=PURPLE)

img.save("xhs-images/highlights.png")

print("✅ 已生成 3 张小红书风格卡片：")
import os
for fn in ["xhs-images/cover.png", "xhs-images/features.png", "xhs-images/highlights.png"]:
    img = Image.open(fn)
    print(f"  {fn}: {img.size[0]}x{img.size[1]}")
