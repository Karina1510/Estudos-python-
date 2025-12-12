#b) Apresentar o total da soma obtida dos cem primeiros números inteiros (1+2+3+4+...+98+99+100).
numero = 0
conta = 1

while conta < 101:
    numero = numero + conta
    print(numero, " + ", conta, " = ", numero)
    conta += 1