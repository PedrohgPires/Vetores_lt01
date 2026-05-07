#Declaração de variaveis 
vetor: float = [0]*30
i: int = 0
soma: float = 0
maior: int = 0
menor: int = 0
media: float = 0
#Inicio

def main():
    global soma, i, maior, media,menor,soma
    for i in range(30):
        vetor[i] = float(input("Digite a nota: "))
        soma = soma+vetor[i]
    
    media = soma/30
    for i in range(30):
        if(vetor[i]>media):
            maior = maior+1
        elif(vetor[i]<media):
            menor = menor+1
            print("Valor abaixo da media:",vetor[i],"na posição:",i)

    print("A quantidade de notas que são acima da media é de:",maior)    

   

if __name__ == '__main__':
    main()

#Fim