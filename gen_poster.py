# -*- coding: utf-8 -*-
"""生成 dsh-system-notify 单张小红书风格宣传图（1080x1440）"""
from PIL import Image, ImageDraw, ImageFont

FONT_BOLD = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_REG = "/System/Library/Fonts/Hiragino Sans GB.ttc"

def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)

PURPLE   = (124, 58, 237)
RED      = (255, 36, 66)
TEAL     = (11, 191, 143)
DARK     = (26, 26, 26)
GRAY     = (102, 102, 102)
WHITE    = (255, 255, 255)
PURPLE_BG= (245, 243, 255)
PURPLE_DEEP=(237, 233, 254)

W, H = 1080, 1440
M = 72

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

# 全局测量用
d = ImageDraw.Draw(Image.new("RGB", (10, 10)))

img, d = new_card(PURPLE_BG, WHITE)
x = M
y = 80

# 徽章
y = badge(d, (x, y), "DSH 插件推荐", PURPLE) + 38

# 大标题
f = font(72, True)
d.text((x, y), "DSH 终于会", font=f, fill=DARK); y += 88
d.text((x, y), "「叫醒」我了", font=f, fill=PURPLE); y += 96

# 副标题
f = font(30, False)
d.text((x, y), "任务跑完 / 需要审批时", font=f, fill=GRAY); y += 42
d.text((x, y), "macOS 系统通知 + 提示音自动提醒你", font=f, fill=GRAY); y += 60

# 铃铛大图标
rr(d, (x, y, x+936, y+210), radius=28, fill=PURPLE_DEEP)
f = font(84, True)
d.text((x+936//2, y+105), "🔔", font=f, fill=PURPLE, anchor="mm")
y += 210 + 44

# 两大场景
def scene(d, y, tag, tag_bg, title, desc, sound):
    rr(d, (x, y, W-M, y+160), radius=22, fill=WHITE, outline=(230, 225, 245), width=2)
    # 左侧色块标签
    rr(d, (x+26, y+34, x+150, y+126), radius=16, fill=tag_bg)
    f = font(40, True)
    d.text((x+88, y+80), tag, font=f, fill=WHITE, anchor="mm")
    # 右侧文字
    f = font(34, True)
    d.text((x+178, y+34), title, font=f, fill=DARK)
    f = font(27, False)
    d.text((x+178, y+80), desc, font=f, fill=GRAY)
    f = font(25, False)
    d.text((x+178, y+118), sound, font=f, fill=PURPLE)
    return y + 160 + 22

y = scene(d, y, "完成", PURPLE, "任务结束",
          "运行 → 空闲，自动通知", "🔊 Glass")
y = scene(d, y, "审批", RED, "需要操作",
          "请求执行时，弹窗提示", "🔊 Ping")
y += 26

# 设计亮点（两列）
rr(d, (x, y, W-M, y+200), radius=22, fill=WHITE, outline=(230, 225, 245), width=2)
f = font(30, True)
d.text((x+30, y+22), "设计亮点", font=f, fill=DARK)

def mini(d, cx, cy, dot, text):
    d.ellipse((cx, cy+6, cx+14, cy+20), fill=dot)
    f = font(27, False)
    d.text((cx+24, cy), text, font=f, fill=(60, 60, 70))
    return cy + 42

y1 = y + 68
y1 = mini(d, x+30, y1, TEAL, "去重提醒，不重复打扰")
y1 = mini(d, x+30, y1, TEAL, "异步发送，不拖慢任务")

y2 = y + 68
y2 = mini(d, x+500, y2, TEAL, "防注入，特殊字符转义")
y2 = mini(d, x+500, y2, TEAL, "MIT 开源，自由修改")

y += 200 + 34

# 安装框
rr(d, (x, y, W-M, y+170), radius=22, fill=(30, 27, 55))
f = font(30, True)
d.text((x+30, y+22), "一键安装", font=f, fill=(167, 139, 250))
f = font(24, False)
code_lines = ["dsh plugin --profile web add",
              "link:/path/to/dsh-system-notify"]
yy = y + 66
for ln in code_lines:
    d.text((x+30, yy), ln, font=f, fill=(226, 220, 245))
    yy += 38
y += 170 + 36

# 底部话题
f = font(28, True)
tag = "#DeepSeekHarness #DSH插件 #效率工具"
wt = d.textlength(tag, font=f)
d.text(((W-wt)//2, y), tag, font=f, fill=PURPLE)

img.save("xhs-images/poster.png")
print("✅ 已生成单张宣传图：xhs-images/poster.png (1080x1440)")
