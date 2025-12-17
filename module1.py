Registreerimine 

from pickletools import stringl 


k=[]
s=[]

def registreerimine(k:list, s:list)->any:
    kasutajanimi=input("Sisesta kasutajanimi: ")
    if kasutajanimi in k:
        return

    print("Kas te tahate parooli ise luua või soovite parooli genereeriminse abi? ")
    valik=input("Valige 1, kui soovite parooli ise luua või valige 2, kui soovite kasutada parooli  genereerimise abi: ")

    if valik==1:
        while True:
            parool=input("Sisesta parool: ")

            number=False 
            lower=False 
            upper=False
            symbol=False 

            for t in parool:
                if t.isdigit():
                    number=True 
                if t.islower():
                    lower=True
                if t.isupper():
                    upper=True 
                if t in ".,:;!_*-+()/#¤%&":
                    symbol=True 

            if number and lower and upper and symbol:
                break
            elif number and symbol:
                break
            else:
                print("Parool ei vasta tingimustele!")

    elif valik=="2":
        parool=genereeri_parol()
        print("Genererimise parool:", parol)
    else:
        print("Vale valik!")
        return

    k.append(kasutajanimi)
    s.append(parool)
    print("Registreerimine õnnestus!")

def genereeri_parool():
    "Parooli genererimise"