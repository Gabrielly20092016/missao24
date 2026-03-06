senha = input("Digite uma senha: ")

pontuacao = 0
tem_numero = False
tem_maiuscula = False
tem_minuscula = False
tem_especial = False

if "123" in senha:
    print("Senha inválida. Não pode conter a sequência 123.")
else:

    if len(senha) >= 8:
        pontuacao += 1
    else:
        print("A senha precisa ter pelo menos 8 caracteres.")

    especiais = "!@#$%&*"

    for caractere in senha:
        if caractere.isdigit():
            tem_numero = True
        if caractere.isupper():
            tem_maiuscula = True
        if caractere.islower():
            tem_minuscula = True
        if caractere in especiais:
            tem_especial = True

    if tem_numero:
        pontuacao += 1
    else:
        print("A senha precisa ter pelo menos um número.")

    if tem_maiuscula and tem_minuscula:
        pontuacao += 1
    else:
        print("A senha precisa ter letras maiúsculas e minúsculas.")

    if tem_especial:
        pontuacao += 1
    else:
        print("A senha precisa ter pelo menos um caractere especial (!@#$%&*).")

    if " " in senha:
        print("A senha não pode conter espaços.")
    else:
        pontuacao += 1

    print("Pontuação:", pontuacao)

    if pontuacao < 3:
        print("Senha fraca")
    elif pontuacao == 3:
        print("Senha média")
    else:
        print("Senha forte")