a = "Olá, mundo!"
print (len(a)) #length mostra a quantidade de caracteres existentes na variável

texto = "Geladeira de vó, vazia nunca fica."
print ("vazia" in texto) #verifica se a palavra descrita existe na frase

if "vazia" in texto:
    print("Sim, já viu casa de vó sem comida?") #só mostra se vazia estiver na frase

print ("cheia" not in texto) #verifica se a palavra não existe na frase

if "cheia" not in texto: #mostra se a palavra não estiver na frase
    print("Além de geladeira cheia, só coisas gostosas também.")

print (a[2:8]) #exibe a string apenas entre os caracteres especificados

print (a[:5]) #exibe até a posição especificada

print (a[2:]) #exibe da posição especificada até o final

print (a[-4:-1])

print (a.lower()) #minúscula

print (a.upper()) #maiúscula

print (a.strip()) #remove qualquer espaço em branco que estiver no inicio ou fim

print (a.replace("O", "R")) #substitui uma letra da string

print (a.split(","))

x = "hello"
y = "world"
z = x + y
print (z)

x = "hello"
y = "world"
z = x + " " +  y
print (z)

age = 20
txt = f"Me chamo Kauan, e tenho {age} anos"
print (txt)

money = 500
txt2 = f"Eu tenho {money:.3f} reais" #define que adicionará 3 decimais 
print (txt2)
