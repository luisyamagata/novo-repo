qt_alunos = int(input('Quantos alunos serão cadastrados? '))
#print(qt_alunos)
cont = 0
turma = [] # cria a lista geral que vai armazenar as listas individuais com os nomes, notas, media e situação de cada aluno
print(turma)
while cont < qt_alunos:
    print(cont)
    aluno = [] # cada aluno tem seus dados armazenados em uma lista que o 'representa'
    nome = input('Digite o nome do(a) Aluno(a): ')
    print(nome)
    aluno.append(nome)
    print(aluno)
    soma = 0
    n1 = float(input('Digite a nota desse aluno na AV1: '))
    soma += n1
    print(n1)
    aluno.append(n1)
    print(aluno)
    n2 = float(input('Digite a nota desse aluno na AV2: '))
    soma += n2
    print(n2)
    aluno.append(n2)
    print(aluno)
    n3 = float(input('Digite a nota desse aluno na AV3: '))
    aluno.append(n3)
    soma += n3
    print(aluno)
    #turma.append(aluno)
    print(turma)
    print(soma)
    media = (soma/3)
    print(media)
    aluno.append(media)
    if media < 5.0:
        situacao = 'REPROVADO'
    elif media >= 5.0 and media < 7.0:
        situacao = 'RECUPERAÇÃO'
    elif media >= 7.0:
        situacao = 'APROVADO!'
    print(situacao)
    aluno.append(situacao)
    turma.append(aluno)
    print(turma)
    cont += 1



