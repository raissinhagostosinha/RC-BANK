class Banco:
    def __init__(self, senha):
        self.senha_correta = senha
        self.saldo = 12.550,00
        self.extrato = []

    def loggin(self):
       senha = input("Digite sua senha: ")
    if senha != self.senha_correta:
        print("Senha incorreta! Acesso negado.")
        return False
        print("\n Acesso aceito")
        return True
    
    def saldo(self):
        print(f"Saldo atual : ")