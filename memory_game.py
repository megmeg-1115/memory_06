import tkinter as tk
import random
from tkinter import messagebox

# カードのペア（6種類×2枚）
cards = ["🍎", "🍋", "🍇", "🍉", "🍒", "🥝"] * 2
random.shuffle(cards)

flipped = []
buttons = []

def flip_card(i):
    if buttons[i]["state"] == "disabled" or len(flipped) == 2:
        return
    buttons[i].config(text=cards[i])
    flipped.append(i)

    if len(flipped) == 2:
        root.after(500, check_match)

def check_match():
    global flipped
    i, j = flipped
    if cards[i] == cards[j]:
        buttons[i].config(state="disabled", bg="#a2d2ff")  # 揃ったカードは薄いブルーに
        buttons[j].config(state="disabled", bg="#a2d2ff")
    else:
        root.after(800, lambda: hide_cards(i, j))
    flipped = []

    if all(b["state"] == "disabled" for b in buttons):
        messagebox.showinfo("クリア！", "ぜんぶ揃いました🎉")

def hide_cards(i, j):
    buttons[i].config(text="❓", bg="#caf0f8")
    buttons[j].config(text="❓", bg="#caf0f8")

# ------------------------
# ウィンドウ設定
# ------------------------
root = tk.Tk()
root.title("神経衰弱06")
root.configure(bg="#bde0fe")  # 背景をやわらかい水色に

# カード配置
for i in range(12):
    btn = tk.Button(
        root, text="❓", width=6, height=3,
        font=("Arial", 20, "bold"),
        bg="#caf0f8", activebackground="#90e0ef",
        fg="#03045e",
        command=lambda i=i: flip_card(i)
    )
    btn.grid(row=i // 4, column=i % 4, padx=10, pady=10)
    buttons.append(btn)

root.mainloop()
