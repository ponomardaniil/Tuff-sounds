import threading
from socket import socket, AF_INET, SOCK_STREAM
from customtkinter import *
from PIL import Image

class MainWindow(CTk):
   def __init__(self):
       super().__init__()
       self.geometry('400x300')
       self.title("Chat Client")
       self.username = "Artem"
       self.label = None
       self.menu_frame = CTkFrame(self, width=30, height=300)
       self.menu_frame.pack_propagate(False)
       self.menu_frame.place(x=0, y=0)
       self.is_show_menu = False
       self.speed_animate_menu = -20
       self.btn = CTkButton(self, text='▶️', command=self.toggle_show_menu, width=30)
       self.btn.place(x=0, y=0)
       self.chat_field = CTkScrollableFrame(self)
       self.chat_field.place(x=0, y=0)
       self.message_entry = CTkEntry(self, placeholder_text='Введіть повідомлення:',  height=40)
       self.message_entry.place(x=0, y=0)
       self.send_button = CTkButton(self, text='>', width=50, height=40, command=self.send_message)
       self.send_button.place(x=0, y=0)
       self.open_img_button = CTkButton(self, text='📂', width=50, height=40, command=self.open_image)
       self.open_img_button.place(x=0, y=0)
       self.adaptive_ui()
       self.add_message("Демонстрація відображення зображення:", CTkImage(Image.open('img.png'), size=(300, 300)))
       try:
           self.sock = socket(AF_INET, SOCK_STREAM)
           self.sock.connect(('localhost', 8080))
           hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату!\n"
           self.sock.send(hello.encode('utf-8'))
           threading.Thread(target=self.recv_message, daemon=True).start()
       except Exception as e:
           self.add_message(f"Не вдалося підключитися до сервера: {e}")

   def toggle_show_menu(self):
       if self.is_show_menu:
           self.is_show_menu = False
           self.speed_animate_menu *= -1
           self.btn.configure(text = '➡️')
           self.show_menu()
       else:
           self.is_show_menu = True
           self.speed_animate_menu *= -1
           self.btn.configure(text='◀️')
           self.show_menu()
           self.label = CTkLabel(self.menu_frame, text = "Name")
           self.label.pack(pady = 30)
           self.entry = CTkEntry(self.menu_frame, placeholder_text = "Your nickname")
           self.entry.pack()
           self.save_button = CTkButton(self.menu_frame, text = "Save", command = self.save_name)
           self.save_button.pack()

   def show_menu(self):
        self.menu_frame.configure(width = self.menu_frame.winfo_width() + self.spend_animate_menu)
       if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
           self.after(10, self.show_menu)
       elif self.menu_frame.winfo_width() >= 60 and not self.is_show_menu:
           self.after(10, self.show_menu)
            if self.label:
                self.label.destroy()
           if getattr(self, 'entry', None)
               self,entry.destroy()
            if getattr(self, 'save_button', None):
                self.save_button.destroy()

   def save_name(self):
        new_name = self.entry.get().strip()
        if mew_name:
            self.username = new_name
            self.add_message(f'Your new nickname: {self.username}')

   def adaptive_ui(self):
       self.menu_frame.configure(height=self.winfo_height())
       self.chat_field.place(x=self.menu_frame.winfo_width())
       self.chat_field.configure(width=self.winfo_width() - self.menu_frame.winfo_width() - 20, height=self.winfo_height() - 40)
       self.send_button.place(x=self.winfo_width() - 50, y=self.winfo_height() - 40)
       self.message_entry.place(x=self.menu_frame.winfo_width(), y=self.send_button.winfo_y())
       self.message_entry.configure(width=self.winfo_width() - self.menu_frame.winfo_width() - 110)
       self.open_img_button.place(x=self.winfo_width() - 105, y=self.send_button.winfo_y())
       self.after(50, self.adaptive_ui)

   def add_message(self, message, img=None):


   def send_message(self):
       pass

   def recv_message(self):
       pass

   def handle_line(self, line):
       pass

   def open_image(self):
       pass

if __name__ == "__main__":
   win = MainWindow()
   win.mainloop()
