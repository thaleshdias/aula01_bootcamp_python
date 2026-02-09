nome_usuario = input("Insira o seu nome: ")
salario_usuario = float(input("Insira o valor do seu salário: "))
pct_bonus = float(input("Insira a porcentagem do seu bonus: "))
ACRESCIMO_SALARIO = 1000

salario_final = ACRESCIMO_SALARIO + salario_usuario * pct_bonus

print(f"O seu salário final é de {salario_final}")
