class Conta:
    #definindo construtor da conta
    def __init__(self, titular, conta):
        self.__titular = titular

        #verificando se a conta tem 4 digitos
        if len(conta) < 4 or len(conta) > 4:
            print("A conta deve ter 4 dígitos.")
        self.__conta = conta
        self.__saldo = 0

    #usando o decorator property
    @property
    def titular(self):
        return self.__titular
    @property
    def conta(self):
        return self.__conta
    @property
    def saldo(self):
        return self.__saldo
    

    #método depósito
    def Deposito(self, novo_saldo):
        if novo_saldo < 0:
            print("O valor depositado é menor que 0")
        else:
            self.__saldo = self.__saldo + novo_saldo
            print(f"Depósito realizado com sucesso: {novo_saldo}. Saldo final: {self.__saldo}")
    
    #método saque
    def Saque(self, saque):
        if saque > self.__saldo:
            print("Saldo insuficiente para saque.")
        else:
            self.__saldo = self.__saldo - saque
            print(f"Saque de {saque} feito com sucesso. Saldo final: {self.__saldo}.")
        