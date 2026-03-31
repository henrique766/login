from database import conectar

def verificar_login(usuario, senha):
    if not usuario.strip() or not senha.strip():
        return "Preencha tudo!"

    try:
        conn = conectar()
        cursor = conn.cursor()

        query = "SELECT * FROM usuarios WHERE usuario=%s AND senha=%s"
        cursor.execute(query, (usuario, senha))

        resultado = cursor.fetchone()

        cursor.close()
        conn.close()

        if resultado:
            return "Login correto!"
        else:
            return "Usuário ou senha incorretos!"

    except Exception as e:
        return f"Erro: {e}"