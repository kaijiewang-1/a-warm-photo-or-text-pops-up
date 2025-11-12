import tkinter as tk
import random
import time
import os
import math
from PIL import Image, ImageTk  # pip install Pillow

# ===================== 可调参数 =====================
IMAGE_DIR = "images"           # 图片文件夹（与脚本同级）
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".gif",".heif"}
DURATION_SECONDS = 30          # 总时长（秒）
INTERVAL_SECONDS = 0.10        # 弹窗间隔（秒）
IMAGE_PROBABILITY = 1.0        # 弹出图片的概率（0~1）
TIP_AUTO_CLOSE_MS = 5000       # 文字弹窗自动关闭时间
IMAGE_AUTO_CLOSE_MS = 5000     # 图片弹窗自动关闭时间
TIP_FONT = ("微软雅黑", 14)
SMALL_TIP_FONT = ("微软雅黑", 16)
# ===================================================

TIPS_1 = [
    '1、一天，白娘子放了个屁。\n许仙：原来你还是条响尾蛇',
    '2、问：有一个白气球和一个黑气球，有天白气球把黑气球整爆了，问黑气球应该怎么办？\n答：告白气球',
    '3、问：一块姜被切成了四块它变成了什么？\n答：姜姜姜姜',
    '4、问：一天一个橙子路上碰见一个香菇，然后橙子就死了，为什么？\n答：因为菌要橙死，橙不得不死\n 回：你错了，橙子可以不死，他可以在身上抹一层果酱，他就不用死了，因为酱在外而菌令有所不受！',
    '5、问：假如生活欺骗了你，我建议你吃披萨。\n答：为什么？\n回：因为披萨有6片8片，没有欺骗',
    '6、问：打雷的时候为什么要装死？\n答：因为假死避雷',
    '7、问：蒜兄弟家有三个儿子：大蒜、中蒜、小蒜，你猜谁最先谈恋爱？\n答：中蒜，因为“后来，我中蒜学会了如何去爱”',
    '8、问：李白不太会拒绝人，不说No，净yes\n答：静夜思？',
    '9、问：有个不识字的盲人，为什么他走着走着就识字了？\n答：因为他走到了十字路口',
    '10、问：甲乙丙丁一起去坐车，为什么丁上不去？\n答：因为坐的是卡丁车',
    '11、问：小动物们聚餐，为什么大象生气了\n答：因为他们聚餐的地方是气象局',
    '12、问：我给你讲个滑稽的故事，一只鸡从坡上滑了下来\n答：然后呢？\n回：讲完了啊，一只鸡从坡上滑了下来，滑鸡',
    '13、问：下雨的时候，为什么鸭子不去避雨？\n答：因为duck不避',
    '14、问：姓铁的为什么没有头发？\n答：因为老铁没毛病',
    '15、问：那年夏天，我捉住了一只蝉，我以为我捉住了整个夏天，没想到，那蝉对我说……\n答：不爱，请别揪蝉',
    '16、问：一只公鸡到了上学的年龄却入学失败，为什么？\n答：因为它交不出免冠照',
    '17、问：你知道海底什么生物最搞笑吗?\n答：不知道回：海鳗，因为海鳗搞笑的',
    '18、问：凉了的热水为什么叫白开水？\n答：因为凉了就白开了',
    '19、问：许仙给白娘子买了顶帽子，但是白娘子不敢戴，为什么？\n答：因为买的是压蛇帽',
    '20、问：你为什么放屁这么大声？\n答：因为我穿了喇叭裤',
    '21、问：迪迦是哪里的？\n答：东北的，因为我迪迦在东北',
    '22、问：你看偶像练习生吗？\n答：不像',
    '23、村民：我们也不知那是何妖精，他们来无影去无踪的，每次都把村子洗劫一空。\n悟空：喔，原来是洗劫精啊',
    '24、问：别人内卷怎么办？\n答：读书，因为读书破万卷',
    '25、问：皮卡丘站起来会变成什么？\n答：皮卡兵',
    '26、问：30万和十年脑血栓你选哪个？\n答：我选十年脑血栓，这样我就有三十年脑血栓了',
    '27、问：一山不容二虎，二山呢？\n答：二三得六',
    '28、问：大禹治水三过家门而不入，他的妻子就在家唱歌以表思念，请问唱的什么歌？\n答：那些年错过的大禹，那些年错过的爱情',
    '29、问：栓Q的反义词是什么？\n答：放P',
    '30、顾客：米线6元，过桥米线12，为什么过桥米线比米线贵6块钱？\n老板：过桥费6块',
]

TIPS_2 = [
    '多喝水哦~', '保持微笑呀', '每天都要元气满满', '记得吃水果', '保持好心情',
    '好好爱自己', '我想你了', '梦想成真', '期待下一次见面', '金榜题名',
    '顺顺利利', '早点休息', '愿所有烦恼都消失', '别熬夜', '今天过得开心嘛', '天冷了，多穿衣服'
]

BG_COLORS = [
    'lightpink', 'skyblue', 'lightgreen', 'lavender', 'lightyellow', 'plum',
    'coral', 'bisque', 'aquamarine', 'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
]

def list_image_files(folder: str):
    if not os.path.isdir(folder):
        return []
    files = []
    for name in os.listdir(folder):
        _, ext = os.path.splitext(name)
        if ext.lower() in IMAGE_EXTS:
            files.append(os.path.join(folder, name))
    return files

class PopupManager:
    def __init__(self, root: tk.Tk, duration_seconds: int, interval_seconds: float,
                 image_dir: str, image_probability: float):
        self.root = root
        self.duration_seconds = duration_seconds
        self.interval_ms = int(interval_seconds * 1000)
        self.end_time = time.time() + duration_seconds
        self.image_files = list_image_files(image_dir)
        self.image_probability = max(0.0, min(1.0, image_probability))
        # 隐藏主窗口
        self.root.withdraw()

    def start(self):
        self._schedule_next()

    def _schedule_next(self):
        if time.time() >= self.end_time:
            # 结束后 1 秒退出（给最后一个弹窗机会自动关闭）
            self.root.after(1000, self.root.quit)
            return
        # 决定弹出图片还是文字
        use_image = (len(self.image_files) > 0) and (random.random() < self.image_probability)
        if use_image:
            self.show_image_popup(random.choice(self.image_files))
        else:
            # 随机两类文案混合
            if random.random() < 0.6:
                self.show_tip_popup(random.choice(TIPS_1))
            else:
                self.show_small_tip_popup(random.choice(TIPS_2))
        # 安排下一次
        self.root.after(self.interval_ms, self._schedule_next)

    # ----------- 工具函数：随机位置 -----------
    def _random_position(self, w: int, h: int):
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = random.randrange(0, max(1, screen_w - w))
        y = random.randrange(0, max(1, screen_h - h))
        return x, y

    # ----------- 文字弹窗（长文案） -----------
    def show_tip_popup(self, text: str):
        window_width, window_height = 500, 160
        x, y = self._random_position(window_width, window_height)

        top = tk.Toplevel(self.root)
        top.title('温馨提示')
        top.geometry(f'{window_width}x{window_height}+{x}+{y}')
        top.attributes('-topmost', True)
        bg = random.choice(BG_COLORS)

        lbl = tk.Label(
            top, text=text, bg=bg, font=TIP_FONT,
            width=40, height=8, wraplength=460, justify="left", anchor="w"
        )
        lbl.pack(fill="both", expand=True)

        # 点击关闭
        lbl.bind("<Button-1>", lambda e: top.destroy())
        top.after(TIP_AUTO_CLOSE_MS, top.destroy)

    # ----------- 文字弹窗（短文案） -----------
    def show_small_tip_popup(self, text: str):
        window_width, window_height = 360, 120
        x, y = self._random_position(window_width, window_height)

        top = tk.Toplevel(self.root)
        top.title('温馨提示')
        top.geometry(f'{window_width}x{window_height}+{x}+{y}')
        top.attributes('-topmost', True)
        bg = random.choice(BG_COLORS)

        lbl = tk.Label(
            top, text=text, bg=bg, font=SMALL_TIP_FONT,
            width=28, height=4, wraplength=320, justify="center"
        )
        lbl.pack(fill="both", expand=True)

        lbl.bind("<Button-1>", lambda e: top.destroy())
        top.after(TIP_AUTO_CLOSE_MS, top.destroy)

    # ----------- 图片弹窗 -----------
    def show_image_popup(self, image_path: str):
        # 先读屏幕尺寸，决定弹窗大小上限
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        # 让弹窗不至于过大（占屏幕的一部分）
        max_w = int(screen_w * 0.5)
        max_h = int(screen_h * 0.5)

        # 打开图片并等比缩放
        try:
            img = Image.open(image_path)
        except Exception as e:
            # 读图失败则降级为文字提示
            self.show_small_tip_popup("图片加载失败，已自动切换为文字提示。")
            return

        orig_w, orig_h = img.size
        scale = min(max_w / orig_w, max_h / orig_h, 1.0)
        new_w, new_h = int(orig_w * scale), int(orig_h * scale)
        if (new_w, new_h) != (orig_w, orig_h):
            img = img.resize((new_w, new_h), Image.LANCZOS)

        # 创建弹窗
        x, y = self._random_position(new_w, new_h)
        top = tk.Toplevel(self.root)
        top.title('温馨提示（照片）')
        top.geometry(f'{new_w}x{new_h}+{x}+{y}')
        top.attributes('-topmost', True)

        # 显示图片（一定要保存引用，否则会被回收）
        imgtk = ImageTk.PhotoImage(img)
        lbl = tk.Label(top, image=imgtk)
        lbl.image = imgtk  # 防止被 GC
        lbl.pack(fill="both", expand=True)

        # 点击图片关闭
        lbl.bind("<Button-1>", lambda e: top.destroy())
        top.after(IMAGE_AUTO_CLOSE_MS, top.destroy)

def main():
    root = tk.Tk()
    app = PopupManager(
        root=root,
        duration_seconds=DURATION_SECONDS,
        interval_seconds=INTERVAL_SECONDS,
        image_dir=IMAGE_DIR,
        image_probability=IMAGE_PROBABILITY
    )
    app.start()
    root.mainloop()

if __name__ == "__main__":
    main()
