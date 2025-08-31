from classes.Cliente import Cliente
from classes.Contas import Conta

cliente1 = Cliente("Kami",21,"11913420180","54071294850")
print("Telefone: " + cliente1.telefone + " " + "Cpf: " + cliente1.cpf)
conta1 = Conta(cliente1, "6565")
print(f"Titular: {cliente1.nome} " + f"Conta: {conta1.conta}")

Conta.Deposito(conta1, 200)
Conta.Deposito(conta1, 400)
Conta.Saque(conta1, 100)