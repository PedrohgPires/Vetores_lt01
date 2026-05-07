#Declaração de variaveis 
vetor: int = [0]*100
i: int = 0
soma: int = 0
maior: int = 0
menor: int = 0
media: int = 0
#Inicio

def main():
    global soma, i, maior, media,menor,soma
    for i in range(100):
        vetor[i] = int(input("Digite um valor inteiro: "))
        soma = soma+vetor[i]
        if (i ==0 ):
            maior = vetor[i]
            menor = vetor[i]
        else:
            if (vetor[i] >= maior):
                maior = vetor[i]
            if (vetor[i] <= menor):
                menor = vetor[i]

        
    media = soma/100
    print("O maior valor do vetor é:",maior,"e o menor valor do vetor é:",menor)
    print("A media dos valores desse vetor é de:",media)

if __name__ == '__main__':
    main()

#Fim