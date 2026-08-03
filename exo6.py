
temp = input("Saisissez la température (ex : 45F ou 102C) : ")

valeur = int(temp[:-1])

unite = temp[-1]

if unite == "F" or unite == "f":
    celsius = (valeur - 32) * 5 / 9
    print("La température en Celsius est de", round(celsius), "degrés.")
elif unite == "C" or unite == "c":
    fahrenheit = (valeur * 9 / 5) + 32
    print("La température en Fahrenheit est de", round(fahrenheit), "degrés.")
    
else:
    
    print("Unité incorrecte.")