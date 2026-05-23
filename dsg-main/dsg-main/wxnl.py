import tkinter as tk
import random
import math

# -------------------------- 配置区域（方便修改）--------------------------
CONFIG = {
    # 弹窗内容文本
    "window_text": "我是大帅哥！",
    # 弹窗标题
    "window_title": "❤",
    # 控制窗口标题
    "control_title": " ",
    # 控制窗口大小
    "control_size": "190x40",
    # 弹窗大小
    "window_size": "200x50",
    # 字体设置
    "font_family": "宋体",
    "font_size": 14,
    "font_weight": "bold",
    # 爱心缩放因子
    "heart_size": 24,
    # 背景颜色列表（在此修改颜色）
    "bg_colors": [
        "lightpink", "skyblue", "lightgreen", "lavender",
        "lightyellow", "plum", "coral", "bisque", "aquamarine",
        "mistyrose", "honeydew", "lavenderblush", "oldlace"
    ],
    # 控制窗口背景色
    "control_bg": "pink",
    # 关闭按钮颜色
    "button_bg": "lightblue",
    # 爱心轮廓显示间隔（毫秒）
    "heart_step_interval": 100,
    # 爱心显示完成后等待时间（毫秒）
    "heart_complete_delay": 200,
    # 随机弹窗间隔（毫秒）
    "random_window_interval": 200,
    # 初始延迟（毫秒）
    "initial_delay": 500,
    # 随机弹窗数量
    "random_window_count": 100
}

# -------------------------- 爱心坐标计算 --------------------------
def heart_x(t, size=CONFIG["heart_size"]):
    """计算爱心形状的x坐标"""
    return size * 16 * (math.sin(t) ** 3)

def heart_y(t, size=CONFIG["heart_size"]):
    """计算爱心形状的y坐标"""
    return -size * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))

# -------------------------- 创建窗口和标签的函数 --------------------------
def create_window_and_label(window, title, width, height, text, font=None):
    """创建窗口并设置标签"""
    if font is None:
        font = (CONFIG["font_family"], CONFIG["font_size"], CONFIG["font_weight"])

    bg = random.choice(CONFIG["bg_colors"])
    window.title(title)
    window.configure(bg=bg)
    window.geometry(f"{width}x{height}")

    label = tk.Label(window, text=text, bg=bg, font=font)
    label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

    return bg

# -------------------------- 主程序 --------------------------
# 创建主窗口（隐藏，先不显示）
root = tk.Tk()
root.withdraw()  # 隐藏主窗口

# 获取屏幕尺寸
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# -------------------------- 创建控制窗口（最先显示）--------------------------
control_window = tk.Toplevel()
control_window.title(CONFIG["control_title"])
control_window.configure(bg=CONFIG["control_bg"])
control_window.geometry(CONFIG["control_size"])

# 设置控制窗口位置为屏幕右上角
control_window.geometry(f"+{screen_width - 190}+0")

# 在控制窗口中创建关闭按钮
button = tk.Button(
    control_window,
    text="点击我关闭所有窗口",
    bg=CONFIG["button_bg"],
    font=(CONFIG["font_family"], 12, "bold")
)
button.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# 设置控制窗口置顶
control_window.attributes("-topmost", True)

# 添加按钮点击事件
def close_all_windows():
    root.destroy()

button.config(command=close_all_windows)

# -------------------------- 第一阶段：显示爱心轮廓 --------------------------
# 计算爱心轮廓的点
heart_points = []
for i in range(0, 628, 10):  # 步长调整
    t = i / 100
    x = heart_x(t)
    y = heart_y(t)
    heart_points.append((x, y))

heart_windows = []  # 存储爱心窗口的引用
heart_index = 0

def show_heart_step():
    """逐步显示爱心轮廓"""
    global heart_index
    if heart_index < len(heart_points):
        x, y = heart_points[heart_index]
        # 将坐标转换为屏幕坐标（爱心居中显示）
        screen_x = int(screen_width / 2 + x)
        screen_y = int(screen_height / 2 + y)

        # 创建爱心窗口
        window = tk.Toplevel()
        create_window_and_label(
            window,
            CONFIG["window_title"],
            200, 50,  # 宽x高
            CONFIG["window_text"],
            (CONFIG["font_family"], CONFIG["font_size"], CONFIG["font_weight"])
        )
        window.geometry(f"200x50+{screen_x}+{screen_y}")

        heart_windows.append(window)
        heart_index += 1
        root.after(CONFIG["heart_step_interval"], show_heart_step)
    else:
        # 爱心显示完成后，等待后显示主窗口并开始随机弹出窗口
        root.after(CONFIG["heart_complete_delay"], show_main_and_start_random)

# -------------------------- 第二阶段：显示主窗口并随机弹出窗口 --------------------------
count = 0

def show_main_and_start_random():
    """显示主窗口并开始随机弹出窗口"""
    # 显示主窗口
    root.deiconify()
    create_window_and_label(
        root,
        CONFIG["control_title"],
        200, 50,
        CONFIG["window_text"],
        (CONFIG["font_family"], CONFIG["font_size"], CONFIG["font_weight"])
    )
    root.geometry("200x50")

    # 开始随机弹出窗口
    root.after(CONFIG["random_window_interval"], create_windows)

def create_windows():
    """创建随机位置的窗口"""
    global count
    if count < CONFIG["random_window_count"]:
        window = tk.Toplevel()
        create_window_and_label(
            window,
            CONFIG["control_title"],
            200, 50,
            CONFIG["window_text"],
            (CONFIG["font_family"], CONFIG["font_size"], CONFIG["font_weight"])
        )

        # 随机位置
        x = random.randint(0, screen_width - 200)
        y = random.randint(0, screen_height - 50)
        window.geometry(f"+{x}+{y}")

        count += 1
        root.after(CONFIG["random_window_interval"], create_windows)

# -------------------------- 启动程序 --------------------------
# 先开始显示爱心轮廓
root.after(CONFIG["initial_delay"], show_heart_step)

# 运行主循环
root.mainloop()