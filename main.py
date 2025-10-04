print ("--bem vindo ao sistema de classificaçao dos alunos!--")

NumALunos = int( input("Digite o numero de alunos na sua sala: "))

media = float(input("Digite a media para aprovaçao:"))

resultado = []
for x in range (NumALunos):
    id = input("\nID do Aluno: ")
    nota = float (input ("Nota: "))
    resultado.append([id, nota])
    print ("Registrado com Sucesso")

print("\n----Resultado Final dos Alunos-----")
for id, nota in resultado:
    if nota >= media:
        print (f"o aluno:", id, "foi aprovado com a nota:", nota,"!")
    elif nota < media:
        print (f"o aluno:", id, "foi reprovado com a nota:", nota, "!")


    

    

    
