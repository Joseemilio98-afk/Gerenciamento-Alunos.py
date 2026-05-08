def mostrar_menu ():
    print("\n=== Sistema de Gerenciamento de Alunos ===")
    print("1 - Calcular Média")
    print("2 - Verificar Situação")
    print("3 - Sair")
mostrar_menu()

opção =int(input("Digite a opção desejada: "))
if opção == 1:
    n1 = float(input("Digite a primeira nota: "))
    n2 = float(input("Digite a segunda nota: "))
    n3 = float(input("Digite a terceira nota: "))
    media = (n1 + n2 + n3) / 3
    print(f"A média do aluno é: {media:.2f}")
elif opção == 2:
    media = float(input("Digite a média do Aluno: "))
    if media >= 60:
        print("Aprovado")
    elif media < 60 and media >= 50:
        print ("Recuperação")
    else:
        print ("Reprovado")
elif opção == 3:
            print("Saindo... Até logo!")
else:    print("Opção inválida. Por favor, escolha uma opção válida.")

            