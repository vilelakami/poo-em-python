class Cliente:
    #definindo construtor
    def __init__(self, nome, idade, telefone, cpf):
        self.__nome = nome
        self.__idade = idade

        #convertendo em str
        telefone = str(telefone)
        cpf = str(cpf)
        
        #verificando se nao tem letra no telefone e no cpf e se possuem 11 digitos
        if not telefone.isdigit():
            print("O telefone deve conter apenas números")
        if len(telefone) != 11:
            print("O telefone deve ter 11 dígitos.")
        self.__telefone = telefone
        if not cpf.isdigit():
            print("O cpf deve conter apenas números")
        if len(cpf) < 11:
            print("O cpd deve ter 11 dígitos.")
        self.__cpf = cpf
    
    #usando o decorator property
    @property
    def nome(self):
        return self.__nome
    @property
    def idade(self):
        return self.__idade
    @property
    def telefone(self):
        return self.__telefone
    @property
    def cpf(self):
        return self.__cpf
    
    @telefone.setter
    def telefone(self, novo_telefone):
        if novo_telefone == self.__telefone:
            print("O número alterado deve ser diferente do anterior.")
        if len(novo_telefone) != 11:
            print("O número deve ter ao menos 11 dígitos.")
        if not novo_telefone.isdigit():
            print("Deve conter apenas números.")
        else:
            self.__telefone = novo_telefone