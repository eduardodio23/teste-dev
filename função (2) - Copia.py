# import os; os.system("cls")

# os.system("cls")
# def comp (a,b):
#     if a > b:
#      print (f"o {a} é maior")
#     else: 
#      print(f"o {b} é maior")

# comp (213, 1)
# comp (90,780)


# def num_mes(numero):
#      meses = { 1 :"janeiro", 2: "fevereiro", 3: "março", 
#               4: "abril", 5: "maio", 6: "junho", 7: "julho", 8: "agosto", 9: "setembro" ,10: "outubro" ,  11: "novembro" , 12: "dezembro" }
#      return meses[numero]  
# numero = int (input("digite o numero do mes que vc quer: "))
# resultado =  num_mes(numero)
# print(resultado)

    

# def temp ( far):
#      temperatura = (far - 32.0) * 5.0/9.0 
#      print (f"a temperatura em celsius é igual a {temperatura:.2f}")
    

# temp(456)
# temp(86)
   
# temperatura = float(input("digite a temperatura em farenheint: "))
# temperatura_celsius = temp(temperatura)

            
# pi = 3.141592
# def cirilo (raio,altura):
#    volume = pi * raio**2 * altura
#    print(f"usando as dimensões: {raio} , {altura}: o volume: {volume:.2f}")
#    return volume 
# cirilo (64,98)


# raio1 = float (input("digite o raio: "))
# altura2 = float (input("digite a altura: "))
# dimensons = cirilo(raio1, altura2)
# print(f"usando as dimensões: {raio1} , {altura2}: o volume: {dimensons:.2f}")



# pi = 3.141592
# def esfera (raio):
#     Volume = (4/3) * pi * raio**3
#     return Volume

# r = float(input("digite o raio da esfera: "))
# volume = esfera(r)
# print (f"o volume da esfera com o raio {r} é  {volume:.2f}")



# def imc (altura, peso ):
#    if altura >= 1.80:
#       print("vc é alto em pai")
#    else:
#        print("não se preocupe em ser baixo :)")
#    if peso == 85:
#       print("tá no peso ideal")
#    elif peso > 85:
#       print("ta com sobrepeso")
#    else:
#       print("abaixo do peso")

#    return f"altura: {altura} m , peso {peso} kg"
# imc (1.23,9)
# imc (1.80,100)

# altura = float(input("digite o seu altura: "))
# peso = float(input("digite sua peso: "))
# resultado = imc(altura,peso)
# print(f"seus resutados são: {resultado}")

# def tempo (horas, minutos,  segundos):
#    totalidade = horas * 3600 + minutos * 60 + segundos
#    print(f"o resultado em segundos é {totalidade}")
#    return totalidade


# tempo (13,34,80)

# h = int (input("digite a hora: "))
# m = int (input("digite os minutos: "))
# s = int (input("digite os segundos: "))

# resultado = tempo(h,m,s)
# print(resultado)


# def quadrado (numero):
#    if numero < 0:
#       print("numeros negativos não são permitidos")
#       return
#    raiz = int(numero ** 0.5)
#    if raiz * raiz == numero:
#       print (f"{numero} é um quadrado perfeito pois {raiz} x {raiz} = {numero}")
#    else:
#       print(f"{numero} não é um quadrado ")
      
# quadrado(8)
# quadrado(9)
# quadrado(1)

# num_inicio = int (input("digite um numero: "))
# resul = quadrado(num_inicio)


# def notas (nota1,nota2,nota3,tipo):
#    if tipo == "A" or tipo == "a":
#       media = (nota1 + nota2 + nota3) / 3
#    elif tipo == "P" or tipo == "p":
#       media = (nota1 * 5 + nota2 * 3 + nota3  * 2) / (5+ 3 + 2)
#    else:
#       print("tipo de media invalido! digite A ou P.")
#       return
   
#    if media >= 6:
#         print(f"Você passou! Sua média foi {media:.2f}")
#    else:
#         print(f"Você não passou. Sua média foi {media:.2f}")

#         return media


# n1 = float (input("digite sua nota 1: "))
# n2 = float (input("digite sua nota 2: "))
# n3 = float (input("digite sua nota 3: "))
# tipo = input(" digite A para aritimetica ou P para ponderada: ")
# resul_notas=notas(n1,n2,n3,tipo)



def calcular (num1,num2, sinal):
    if sinal ==  "+":
       resultado = num1 + num2
    elif sinal == "-":
        resultado = num1 - num2
    elif sinal == "/":
        resultado = num1 / num2
    elif sinal == "*":
        resultado = num1 * num2
        if num2 != 0:
            resultado = num1 / num2
        else: print("divisão por zero não é permitida")
        return None
    else:
        print("simbolo invalido! use +, -, * ou /")
        return None
    return resultado

numero1 = int (input("digite um numero: "))
numero2 = int (input("digite outro numero: "))
valor = input("digite um sinal para esse oq quer calcular: ")
resultado = calcular(numero1,numero2,valor)
if resultado is not None:
 print(resultado)