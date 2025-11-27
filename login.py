import flet as ft

# Base de usuários (inicial)
usuarios = {
    "marcos": "1234",
    "ana": "admin",
}


def main(page: ft.Page):
    page.title = "Sistema de Login - Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # -----------------------------
    # CAMPOS GLOBAIS
    # -----------------------------
    usuario_login = ft.TextField(label="Usuário", width=250)
    senha_login = ft.TextField(label="Senha", password=True, width=250)
    erro_login = ft.Text("", color="red")

    novo_usuario = ft.TextField(label="Novo usuário", width=250)
    nova_senha = ft.TextField(label="Nova senha", password=True, width=250)
    erro_cadastro = ft.Text("", color="red")
    sucesso_cadastro = ft.Text("", color="green")

    # -----------------------------
    # TELA HOME
    # -----------------------------
    def tela_home(usuario):
        page.controls.clear()
        page.add(
            ft.Column(
                [
                    ft.Text(f"Bem-vindo, {usuario}!", size=30, weight="bold"),
                    ft.ElevatedButton("Sair", on_click=lambda e: tela_login())
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
        page.update()

    # -----------------------------
    # VALIDAR LOGIN
    # -----------------------------
    def fazer_login(e):
        usuario = usuario_login.value
        senha = senha_login.value

        if usuario in usuarios and usuarios[usuario] == senha:
            tela_home(usuario)
        else:
            erro_login.value = "Credenciais inválidas!"
            page.update()

    # -----------------------------
    # CADASTRAR NOVO USUÁRIO
    # -----------------------------
    def cadastrar_usuario(e):
        user = novo_usuario.value
        senha = nova_senha.value

        if not user or not senha:
            erro_cadastro.value = "Preencha todos os campos!"
            sucesso_cadastro.value = ""
            page.update()
            return

        if user in usuarios:
            erro_cadastro.value = "Usuário já existe!"
            sucesso_cadastro.value = ""
            page.update()
            return

        # Adiciona ao banco de dados
        usuarios[user] = senha

        erro_cadastro.value = ""
        sucesso_cadastro.value = "Usuário criado com sucesso!"

        # Limpa os campos
        novo_usuario.value = ""
        nova_senha.value = ""

        page.update()

    # -----------------------------
    # TELA DE CADASTRO
    # -----------------------------
    def tela_cadastro():
        erro_cadastro.value = ""
        sucesso_cadastro.value = ""
        page.controls.clear()

        page.add(
            ft.Column(
                [
                    ft.Text("Criar nova conta", size=26, weight="bold"),
                    novo_usuario,
                    nova_senha,
                    erro_cadastro,
                    sucesso_cadastro,
                    ft.ElevatedButton("Cadastrar", on_click=cadastrar_usuario),
                    ft.TextButton("Voltar ao login", on_click=lambda e: tela_login())
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
        page.update()

    # -----------------------------
    # TELA DE LOGIN
    # -----------------------------
    def tela_login():
        usuario_login.value = ""
        senha_login.value = ""
        erro_login.value = ""

        page.controls.clear()
        page.add(
            ft.Column(
                [
                    ft.Text("Login", size=28, weight="bold"),
                    usuario_login,
                    senha_login,
                    erro_login,
                    ft.ElevatedButton("Entrar", on_click=fazer_login),
                    ft.TextButton("Criar Conta", on_click=lambda e: tela_cadastro()),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
        page.update()

    tela_login()


ft.app(target=main)
