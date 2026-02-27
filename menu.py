from customtkinter import *
import random #add

#add
set_appearance_mode("Dark")
set_default_color_theme("dark-blue")

class Ball:
    def __init__(self, canvas, width, height):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.r = random.randint(10, 30)
        self.dx = random.choice([-1, 1]) * random.uniform(0.5, 1.5)
        self.dy = random.choice([-1, 1]) * random.uniform(0.5, 1.5)
        self.color = random.choice(["#00ffcc", "#ff66cc", "#3399ff", "#ccff33", "#ff9933"])

    def move(self):
        self.x += self.dx
        self.y += self.dy

        if self.x < 0 or self.x > self.width:
            self.dx *= -1
        if self.y < 0 or self.y > self.height:
            self.dy *= -1

    def draw(self):  # Метод класу для відображення об'єкта на полотні (canvas)
        self.canvas.create_oval(  # Створює еліпс (у цьому випадку коло) на canvas
            self.x - self.r,  # Ліва координата (x - радіус) – край кола зліва
            self.y - self.r,  # Верхня координата (y - радіус) – край кола зверху
            self.x + self.r,  # Права координата (x + радіус) – край кола справа
            self.y + self.r,  # Нижня координата (y + радіус) – край кола знизу
            fill=self.color,  # Колір заливки кола
            outline=""  # Відсутність обведення (контур не відображається)
        )

#add
class ConnectWindow(CTk):
    def __init__(self):
        super().__init__()
        self.name = "" #correct
        self.host = "" #correct
        self.port = "" #correct
        self.title("Agario Launcher")
        self.geometry("700x500") #correct
        #add
        self.resizable(False, False)
        self.canvas = CTkCanvas(self, width=700, height=500, bg="#111111", highlightthickness=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)

        self.balls = [Ball(self.canvas, 700, 500) for _ in range(15)]

        self.title_label = CTkLabel( #correct
            self, text="⚡ AGARIO BATTLE ⚡", font=("Comic Sans MS", 48, "bold"), text_color="#00FFAA",
            bg_color="transparent"
        )
        self.title_label.place(relx=0.5, y=40, anchor="center")
        #add
        #correct
        self.name_entry = CTkEntry(self, placeholder_text="🎮 Ваш нікнейм", width=350, height=50, corner_radius=15)
        self.name_entry.place(relx=0.5, y=150, anchor="center")

        self.host_entry = CTkEntry(self, placeholder_text="🌐 IP сервера", width=350, height=50, corner_radius=15)
        self.host_entry.place(relx=0.5, y=220, anchor="center")

        self.port_entry = CTkEntry(self, placeholder_text="🔌 Порт сервера", width=350, height=50, corner_radius=15)
        self.port_entry.place(relx=0.5, y=290, anchor="center")   # Вирівнює елемент по горизонталі по центру (50% ширини вікна)
        # Фіксована вертикальна координата 290 пікселів від верхнього краю

        self.start_button = CTkButton(
            self, text="🚀 Старт гри!", command=self.open_game,
            fg_color="#00cc66", hover_color="#00e673",
            width=200, height=60, font=("Comic Sans MS", 24, "bold"), corner_radius=20
        )
        self.start_button.place(relx=0.5, y=380, anchor="center")
        self.animate()#add
        #correct
    #add
    def animate(self):
        self.canvas.delete("all")

        for ball in self.balls:
            ball.move()
            ball.draw()

        self.after(30, self.animate)  # Оновлювати кожні 30мс
    #add
    def open_game(self):
        self.name = self.name_entry.get()
        self.host = self.host_entry.get()
        self.port = int(self.port_entry.get())
        #add
        if not self.name:
            self.name = f"Player{random.randint(100, 999)}"

        if not self.host or not self.port:
            print("Заповніть IP та порт!")
            return

        print(f"Підключення як '{self.name}' до {self.host}:{self.port}")
        #add
        self.destroy()


if __name__ == "__main__":
    app = ConnectWindow()
    app.mainloop()
