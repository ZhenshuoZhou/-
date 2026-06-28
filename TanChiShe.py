import tkinter as tk
import random

# ================= 基础设置 =================
WIDTH = 600
HEIGHT = 600
CELL_SIZE = 20
SPEED = 150  # 数字越大，蛇移动得越慢

BG_COLOR = "#0f172a"
GRID_COLOR = "#1e293b"
SNAKE_HEAD = "#22c55e"
SNAKE_BODY = "#86efac"
FOOD_COLOR = "#ef4444"

snake = []
foods = []
direction = "Right"
next_direction = "Right"
score = 0
game_running = False
game_over = False


# ================= 游戏逻辑 =================
def create_one_food():
    """生成一个食物，不能出现在蛇身和已有食物上"""
    while True:
        x = random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        y = random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE

        if (x, y) not in snake and (x, y) not in foods:
            return x, y


def create_foods():
    """根据分数生成食物数量"""
    global foods

    foods = []

    if score > 30:
        food_count = random.randint(1, 3)
    else:
        food_count = 1

    for _ in range(food_count):
        foods.append(create_one_food())


def start_game():
    """开始或重新开始游戏"""
    global snake, direction, next_direction, score, game_running, game_over

    snake = [
        (300, 300),
        (280, 300),
        (260, 300)
    ]

    direction = "Right"
    next_direction = "Right"
    score = 0

    create_foods()

    game_running = True
    game_over = False

    start_button.place_forget()

    draw_game()
    move_snake()


def change_direction(event):
    """方向控制，禁止直接反向"""
    global next_direction

    key = event.keysym

    if not game_running:
        return

    if key == "Up" and direction != "Down":
        next_direction = "Up"
    elif key == "Down" and direction != "Up":
        next_direction = "Down"
    elif key == "Left" and direction != "Right":
        next_direction = "Left"
    elif key == "Right" and direction != "Left":
        next_direction = "Right"


def move_snake():
    """移动蛇"""
    global score, direction, game_running, game_over

    if not game_running or game_over:
        return

    direction = next_direction

    head_x, head_y = snake[0]

    if direction == "Up":
        new_head = (head_x, head_y - CELL_SIZE)
    elif direction == "Down":
        new_head = (head_x, head_y + CELL_SIZE)
    elif direction == "Left":
        new_head = (head_x - CELL_SIZE, head_y)
    else:
        new_head = (head_x + CELL_SIZE, head_y)

    # 穿墙效果：超出边界后从另一侧出现
    new_head = (
        new_head[0] % WIDTH,
        new_head[1] % HEIGHT
    )

    eating = new_head in foods

    # 没有吃食物时，尾巴会移动，所以撞到原尾巴不算死亡
    body_to_check = snake if eating else snake[:-1]

    # 只有蛇头碰到身体才死亡
    if new_head in body_to_check:
        end_game()
        return

    snake.insert(0, new_head)

    if eating:
        score += 10
        foods.remove(new_head)

        # 吃完当前所有食物后，重新生成食物
        if len(foods) == 0:
            create_foods()
    else:
        snake.pop()

    draw_game()
    root.after(SPEED, move_snake)


def end_game():
    """游戏结束"""
    global game_running, game_over

    game_running = False
    game_over = True

    canvas.create_rectangle(
        90, 210, 510, 390,
        fill="#020617",
        outline="#38bdf8",
        width=2
    )

    canvas.create_text(
        WIDTH // 2,
        255,
        text="游戏结束",
        fill="white",
        font=("Microsoft YaHei", 34, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        310,
        text=f"最终得分：{score}",
        fill="#facc15",
        font=("Microsoft YaHei", 22, "bold")
    )

    start_button.config(text="重新开始")
    start_button.place(x=WIDTH // 2 - 65, y=340)


# ================= 画面绘制 =================
def draw_background():
    """绘制背景"""
    canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill=BG_COLOR, outline="")

    # 绘制网格线
    for i in range(0, WIDTH, CELL_SIZE):
        canvas.create_line(i, 0, i, HEIGHT, fill=GRID_COLOR)

    for j in range(0, HEIGHT, CELL_SIZE):
        canvas.create_line(0, j, WIDTH, j, fill=GRID_COLOR)

    # 顶部信息栏
    canvas.create_rectangle(0, 0, WIDTH, 55, fill="#020617", outline="")

    canvas.create_text(
        95,
        28,
        text=f"分数：{score}",
        fill="#facc15",
        font=("Microsoft YaHei", 17, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        28,
        text="Python 贪吃蛇小游戏",
        fill="#e0f2fe",
        font=("Microsoft YaHei", 18, "bold")
    )

    if score > 30:
        canvas.create_text(
            WIDTH - 120,
            28,
            text="多食物模式",
            fill="#38bdf8",
            font=("Microsoft YaHei", 14, "bold")
        )


def draw_game():
    """绘制游戏主体"""
    canvas.delete("all")
    draw_background()

    # 绘制食物
    for fx, fy in foods:
        # 食物发光效果
        canvas.create_oval(
            fx - 4, fy - 4,
            fx + CELL_SIZE + 4, fy + CELL_SIZE + 4,
            fill="#7f1d1d",
            outline=""
        )

        canvas.create_oval(
            fx + 3, fy + 3,
            fx + CELL_SIZE - 3, fy + CELL_SIZE - 3,
            fill=FOOD_COLOR,
            outline=""
        )

    # 绘制蛇
    for index, (x, y) in enumerate(snake):
        if index == 0:
            color = SNAKE_HEAD
            outline = "#bbf7d0"
        else:
            color = SNAKE_BODY
            outline = ""

        canvas.create_rectangle(
            x + 2, y + 2,
            x + CELL_SIZE - 2, y + CELL_SIZE - 2,
            fill=color,
            outline=outline,
            width=2
        )


def draw_start_screen():
    """开始界面"""
    canvas.delete("all")
    draw_background()

    canvas.create_text(
        WIDTH // 2,
        210,
        text="贪吃蛇小游戏",
        fill="white",
        font=("Microsoft YaHei", 36, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        265,
        text="方向键控制移动，穿墙不会死亡",
        fill="#cbd5e1",
        font=("Microsoft YaHei", 15)
    )

    canvas.create_text(
        WIDTH // 2,
        300,
        text="分数超过30后，会随机出现1到3个食物点",
        fill="#94a3b8",
        font=("Microsoft YaHei", 14)
    )

    start_button.place(x=WIDTH // 2 - 65, y=350)


# ================= 创建窗口 =================
root = tk.Tk()
root.title("Python 美化版贪吃蛇")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, highlightthickness=0)
canvas.pack()

start_button = tk.Button(
    root,
    text="开始游戏",
    command=start_game,
    font=("Microsoft YaHei", 14, "bold"),
    bg="#38bdf8",
    fg="#020617",
    activebackground="#0ea5e9",
    activeforeground="white",
    relief="flat",
    width=10,
    height=1,
    cursor="hand2"
)

root.bind("<KeyPress>", change_direction)

draw_start_screen()

root.mainloop()
