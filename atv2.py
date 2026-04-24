beta = input('Voce é beta ou sigma?')
if beta == "sigma":
    beta = "sigma"
else:
    beta = "beta"

aura = int(input('Quanto de aura voce tem? (max = 1000)'))
if aura >= 1000:
    aura = 1000

moggado = False
sixseven = False
if beta == "beta":
    moggado = input("Voce ja foi moggado? s/n ")
    if moggado == 'n':
        print('pabens')
        moggado = False
    else:
        moggado = True
else:
    sixseven = input("Voce ja fez o six seven? s/n")
    if sixseven == 'n':
        print('pabens')
        sixseven = False
    else:
        sixseven = True

if moggado == True or sixseven == True:
    print('Não sobrou nada')
    aura -= 500
    print(f'Aura = {aura}')
else:
    print('Sobrou tudo')
    print(f'Aura = {aura}')