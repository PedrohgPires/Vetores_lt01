import platform
import subprocess
#Declaração de variaveis 
nome:  str = ''

#Inicio
def prop_os():
    system: str = ''
    system = platform.system()
    return system

def abre_processo(processo,nome):
    vetor_processo: str = []
    vetor_processo = processo.split(' ')
    saida = subprocess.Popen(vetor_processo, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    while True:
        linha = saida.stdout.readline().decode('utf-8', errors='ignore')
        if not linha:
            break
        if nome == "Windows" and "Mdia =" in linha:
           mvdia = linha.split("Mdia = ")
           print("Média Windows:", mvdia[1])
        elif nome == "Linux" and "avg" in linha:
            avg = linha.split("=")
            separando = avg[1].split("/")
            resultado_final = separando[1]
            print("Média Linux:", resultado_final, "ms")

def main():
    nome = prop_os()
    processo: str = ''
    if (nome == "Windows"):
        processo = 'ping -4 -n 10 www.google.com.br'
        abre_processo(processo,nome)
    
    elif (nome == "Linux"):
        processo = 'ping -4 -c 10 www.google.com.br'
        abre_processo(processo,nome)
    else:
        print("Sistema operacional não suportado")


if __name__ == '__main__':
    main()

#Fim