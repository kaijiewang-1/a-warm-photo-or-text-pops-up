import tkinter as tk
import random
import threading
import time
import math

def show_warm_tip():
    # 创建窗口
    window = tk.Tk()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    # 设置窗口大小
    window_width = 400
    window_height = 100
    
    # 随机窗口位置（确保窗口完全显示在屏幕内）
    x = random.randrange(0, screen_width - window_width)
    y = random.randrange(0, screen_height - window_height)
    
    # 设置窗口标题和大小位置
    window.title('温馨提示')
    window.geometry(f'{window_width}x{window_height}+{x}+{y}')
    
    # 提示文字列表
    tips = [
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
    
    tip = random.choice(tips)
    
    # 多样的背景颜色
    bg_colors = [
        'lightpink', 'skyblue', 'lightgreen', 'lavender',
        'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
        'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
    ]
    
    bg = random.choice(bg_colors)
    
    # 创建标签并显示文字
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑', 14),
        width=40,
        height=10,
        wraplength=400  # 添加自动换行
    ).pack()
    
    # 窗口置顶显示
    window.attributes('-topmost', True)
    
    # 设置定时消失（5秒后自动关闭）
    window.after(5000, window.destroy)
    
    window.mainloop()

def create_window_at_position(x, y):
    # 创建窗口
    window = tk.Tk()
    
    # 设置窗口大小和位置
    window_width = 300
    window_height = 100
    window.title('温馨提示')
    window.geometry(f'{window_width}x{window_height}+{x}+{y}')
    
    # 提示文字列表
    tips = [
        '多喝水哦~', '保持微笑呀', '每天都要元气满满',
        '记得吃水果', '保持好心情', '好好爱自己', '我想你了',
        '梦想成真', '期待下一次见面', '金榜题名',
        '顺顺利利', '早点休息', '愿所有烦恼都消失',
        '别熬夜', '今天过得开心嘛', '天冷了，多穿衣服'
    ]
    
    tip = random.choice(tips)
    
    # 多样的背景颜色
    bg_colors = [
        'lightpink', 'skyblue', 'lightgreen', 'lavender',
        'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
        'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
    ]
    
    bg = random.choice(bg_colors)
    
    # 创建标签并显示文字
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑', 16),
        width=30,
        height=3,
        wraplength=400
    ).pack()
    
    # 窗口置顶显示
    window.attributes('-topmost', True)
    
    # 设置定时消失（3秒后自动关闭）
    window.after(30000, window.destroy)
    
    window.mainloop()

def random_windows_for_duration(duration_seconds=10, interval=0.1):
    """在指定时间内随机弹出窗口"""
    end_time = time.time() + duration_seconds
    
    while time.time() < end_time:
        # 创建新线程显示窗口
        thread = threading.Thread(target=show_warm_tip)
        thread.daemon = True
        thread.start()
        
        # 等待一段时间再创建下一个窗口
        time.sleep(interval)

# 主程序
if __name__ == "__main__":
    random_windows_for_duration(30, 0.1)#
  