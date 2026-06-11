from math import gcd
                                                     #isso tem que encontrar meu inverso modular
def inverso_modular(e, phi):
 for d in range(2, phi):
  if (e * d) % phi == 1:
    return d
    return None
                                                        #e aqui geerar chaves RSA
def gerar_chaves():
    p = 11
    q = 17
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 7
    d = inverso_modular(e, phi)
    return (n, e), (n, d)
                                                                          
def criptografar(mensagem, chave_publica):
    n, e = chave_publica                                            #criptografar
    criptografada = []

    for caractere in mensagem:
     m = ord(caractere)
     c = pow(m, e, n)
     criptografada.append(c)
    return criptografada
                                                                                #decriptografar
def descriptografar(mensagem_cifrada, chave_privada):
    n, d = chave_privada
    texto = ""

    for numero in mensagem_cifrada:
      m = pow(numero, d, n)
      texto += chr(m)
    return texto
                                                                         #e aqui vai fica o meu  programa principal
chave_publica, chave_privada = gerar_chaves()

while True:

    print("\n RSA ")
    print("1-Mostrar Chaves")
    print("2-Criptografar")
    print("3-Descriptografar")
    print("0-Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        print("\nChave Pública:")
        print(chave_publica)
        print("\nChave Privada:")
        print(chave_privada)

    elif opcao == "2":
        mensagem = input("Mensagem: ")
        cifrada = criptografar(mensagem, chave_publica)
        print("\nMensagem Criptografada:")
        print(cifrada)
    elif opcao == "3":
        entrada = input(
            "Coloque a mensagem criptografada: "
        )
        entrada = entrada.replace("[", "")
        entrada = entrada.replace("]", "")
        numeros = [int(x.strip()) for x in entrada.split(",")]
        texto = descriptografar(
        numeros,
        chave_privada
        )
        print("\nMensagem Original:")
        print(texto)
    elif opcao == "0":
        print("Encerrando...")
        break
    else:
        print("Opção inválida.")