import platform
import subprocess
#Declaração de variaveis 
nome:  str = ''
escolha: int = 0

#Inicio
def os():
    system: str = ''
    system = platform.system()
    return system

def proc(comando):
    vetor: list = []
    vetor = comando.split(' ')
    subprocess.run(vetor)


def main():
        global escolha
        nome = os()
        processo: str = ''
        listar: str = ''
        matar_PID: str = ''
        matar_Nome: str = ''
        if (nome == "Windows"):
            listar = 'TASKLIST /FO TABLE'
            matar_PID = 'TASKKILL /PID '
            matar_Nome = 'TASKKILL /IM '
        
       

    
        elif (nome == "Linux"):
             listar = 'ps -ef'
             matar_PID = 'kill -9 '
             matar_Nome = 'pkill -f '
       
        else:
             print("Sistema operacional não suportado")

        while escolha != 9: 
            escolha = int(input("1) para listar os processos, 2) para matar por PID, 3) para matar por nome e 9) para encerrar a aplicação"))
            if escolha == 1:
                proc(listar)

            elif escolha == 2:
                pid = input("Digite o PID: ")
                proc(matar_PID + pid)

            elif escolha == 3:
                nome_proc = input("Digite o nome do processo: ")
                proc(matar_Nome + nome_proc)

            elif escolha == 9:
                print("Encerrado o programa")

            else:
                 print("Opção inválida")
    
if __name__ == '__main__':
    main()

#Fim