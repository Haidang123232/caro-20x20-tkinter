import tkinter as tk
from tkinter import messagebox

# Cấu hình bàn cờ
n = 20
luot = "X"
dem = 0
ban_co = []

# Kiểm tra người thắng
def kiem_tra(hang, cot):
    huong = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for dx, dy in huong:
        dem_o = 1

        # Kiểm tra một phía
        for i in range(1, 5):
            x = hang + dx * i
            y = cot + dy * i

            if 0 <= x < n and 0 <= y < n:
                if ban_co[x][y] == luot:
                    dem_o += 1
                else:
                    break
            else:
                break

        # Kiểm tra phía ngược lại
        for i in range(1, 5):
            x = hang - dx * i
            y = cot - dy * i

            if 0 <= x < n and 0 <= y < n:
                if ban_co[x][y] == luot:
                    dem_o += 1
                else:
                    break
            else:
                break

        if dem_o >= 5:
            return True

    return False


# Xử lý khi nhấn ô cờ
def danh_co(hang, cot):
    global luot, dem

    if ban_co[hang][cot] != "":
        return

    ban_co[hang][cot] = luot
    nut[hang][cot].config(
        text=luot,
        fg="red" if luot == "X" else "blue"
    )

    dem += 1

    if kiem_tra(hang, cot):
        messagebox.showinfo("Kết quả", "Người chơi " + luot + " chiến thắng!")
        khoa_ban_co()
        return

    if dem == n * n:
        messagebox.showinfo("Kết quả", "Trận đấu hòa!")
        return

    luot = "O" if luot == "X" else "X"
    nhan_luot.config(text="Lượt chơi: " + luot)


# Khóa bàn cờ khi kết thúc
def khoa_ban_co():
    for i in range(n):
        for j in range(n):
            nut[i][j].config(state="disabled")


# Chơi lại
def choi_lai():
    global luot, dem, ban_co

    luot = "X"
    dem = 0
    ban_co = [["" for j in range(n)] for i in range(n)]

    for i in range(n):
        for j in range(n):
            nut[i][j].config(
                text="",
                state="normal"
            )

    nhan_luot.config(text="Lượt chơi: X")


# Tạo giao diện
root = tk.Tk()
root.title("Game cờ Caro 20x20")
root.geometry("900x750")

nhan_tieu_de = tk.Label(
    root,
    text="GAME CỜ CARO 20x20",
    font=("Arial", 20, "bold")
)
nhan_tieu_de.pack(pady=10)

nhan_luot = tk.Label(
    root,
    text="Lượt chơi: X",
    font=("Arial", 15, "bold")
)
nhan_luot.pack(pady=5)

khung = tk.Frame(root)
khung.pack()

nut = []

ban_co = [["" for j in range(n)] for i in range(n)]

for i in range(n):
    hang_nut = []

    for j in range(n):
        b = tk.Button(
            khung,
            text="",
            width=3,
            height=1,
            font=("Arial", 9, "bold"),
            command=lambda x=i, y=j: danh_co(x, y)
        )

        b.grid(row=i, column=j)
        hang_nut.append(b)

    nut.append(hang_nut)


# Nút chơi lại
tk.Button(
    root,
    text="CHƠI LẠI",
    font=("Arial", 13, "bold"),
    bg="lightgreen",
    command=choi_lai
).pack(pady=15)

root.mainloop()


