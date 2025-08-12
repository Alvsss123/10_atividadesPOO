class Usuario:
    def __init__(self, name: str, password: str):
        self.__name = name
        self.__password = password

    # Método para autenticar o usuário
    def authenticate(self, input_password: str) -> bool:
        return input_password == self.__password

    # Método para alterar a senha com validação
    def change_password(self, new_password: str):
        if len(new_password) < 6:
            raise ValueError("A nova senha deve ter pelo menos 6 caracteres.")
        self.__password = new_password

# ============================
# Teste da classe Usuario
# ============================

# Criando uma instância de Usuario
usuario = Usuario("Henrique", "senha123")

# Testando autenticação correta
print("Autenticação com senha correta:", usuario.authenticate("senha123"))  # True

# Testando autenticação incorreta
print("Autenticação com senha incorreta:", usuario.authenticate("errada"))  # False

# Tentando alterar a senha com uma senha fraca
try:
    usuario.change_password("123")
except ValueError as e:
    print("Erro ao alterar senha:", e)

# Alterando a senha corretamente
usuario.change_password("novaSenha456")

# Testando autenticação com a nova senha
print("Autenticação com nova senha:", usuario.authenticate("novaSenha456"))  # True
