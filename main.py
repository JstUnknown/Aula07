import time
verde="\033[92m"
reset="\033[0m"

def hacker_print(texto,delay=0.03):
    for letra in texto :
        print(verde+letra+reset, end="",flush=True)
        time.sleep(delay)
    print()

def decodificar(codigo):
    senha=""
    for letra in codigo:
        senha+=chr(ord(letra)-3)
    return senha

hacker_print("iniciando terminal...")
time.sleep(0.5)
hacker_print("conectando ao servidor...")
time.sleep(0.5)
hacker_print("codigo interceptado!\n")

codigo=input(verde+">>>cole o codigo recebido"+reset)

hacker_print("\n quebrando criptografia")
time.sleep(1)
senha=decodificar(codigo)

hacker_print("\n acesso revelado")
hacker_print("senha decoberta: "+senha)
time.sleep(1)