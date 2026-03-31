import tkinter as tk
from backend import verificar_login

def iniciar_app():
    def clicar_login():
        usuario = entry_us.get()
        senha = entry_s.get()

        resultado = verificar_login(usuario, senha)
        label_resultado.config(text=resultado)

    janela = tk.Tk()
    janela.title("Login")
    janela.geometry("500x400")
    janela.configure(bg="black")

    frame = tk.Frame(janela, bg="black")
    frame.pack(expand=True)

    tk.Label(frame, text="LOGIN", font=("Arial", 15), bg="black", fg="white").grid(row=0, column=0, columnspan=2)

    tk.Label(frame, text='Usuario:', bg="black", fg="white").grid(row=1, column=0)
    entry_us = tk.Entry(frame)
    entry_us.grid(row=1, column=1)

    tk.Label(frame, text="Senha:", bg="black", fg="white").grid(row=2, column=0)
    entry_s = tk.Entry(frame, show="*")
    entry_s.grid(row=2, column=1)

    tk.Button(frame, text="Entrar", command=clicar_login).grid(row=3, columnspan=2, pady=10)

    label_resultado = tk.Label(frame, text="", bg="black", fg="white")
    label_resultado.grid(row=4, columnspan=2)

    janela.mainloop()