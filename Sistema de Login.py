import tkinter as tk
import mysql.connector

def login():
    usuario = entry_us.get()
    senha = entry_s.get()

#strip seria para tirar o " " do começo e do final da string, ou seja, para evitar que o usuário coloque um espaço 
# em branco e isso atrapalhe o login
    if not usuario.strip() or not senha.strip():
        print("Preencha tudo!")
        return

    if usuario == "admin" and senha == "123":
        print("Login correto!")
    else:
        print("Usuário ou senha incorretos!")


#janela 
janela = tk.Tk()
janela.title("login")
janela.geometry("500x400")
janela.configure(bg="black")
#frame
frame = tk.Frame(janela,bg="black")
frame.pack(expand=True)


#texto
tk.Label(frame, text="LOGIN", font=("Arial", 15), bg="black", fg="white").grid(row=0, column=0,columnspan=2)


#usario
tk.Label(frame, text='Usuario?', font=("arial",10),bg="black", fg="white").grid(row=1, column=0,)
entry_us = tk.Entry(frame)
entry_us.grid(row=1, column=1)  

#login
tk.Label(frame,text= "Senha?", font=("arial",10),bg="black",fg= "white").grid(row=2, column=0,)
entry_s = tk.Entry(frame, show="*")
entry_s.grid(row=2 , column=1)


tk.Button(frame,text="Cadastrar",command=login).grid(row=3,columnspan=2,pady=10)


janela.mainloop()
