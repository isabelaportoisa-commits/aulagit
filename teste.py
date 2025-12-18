while True :
    print("Tente adivinhar o nome secreto!")
    nome=input('insira um nome:')
    if nome=="ana" or nome=='Ana':
        print('Parabéns voce acertou!')
        break
    else:
        print('Errou! ... Tente novamente!')