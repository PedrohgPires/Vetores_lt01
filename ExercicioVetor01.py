#Declaração de variaveis 
vetor: int = [0]*50
i: int = 0
soma: int = 0
somaImpar: int = 0
cont: int = 0
media: int = 0
#Inicio

def main():
    global soma, cont, somaImpar, media
    for i in range(50):
        vetor[i] = int(input("Digite um valor inteiro: "))
        if (vetor[i]>=10 and vetor[i]<=200):
            soma = soma+vetor[i]
            cont = cont+1
        if (vetor[i] % 2 != 0):
            somaImpar = somaImpar+vetor[i]
    if cont == 0:
        print("A média dos valores entre 10 e 200 é nula, pois não existem esses valores dentro do vetor")
        print("A soma dos numeros impares desse vetor é de:",somaImpar)
    
    else:
        media = soma/cont
        print("A média dos valores entre 10 e 200 é de:",media)
        print("A soma dos numeros impares desse vetor é de:",somaImpar)

if __name__ == '__main__':
    main()

#Fim