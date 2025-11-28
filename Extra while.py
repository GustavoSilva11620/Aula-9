import time



nsecret=2
resposta=int(input("qual é o numero secreto?"))
while resposta !=2:
    print("numero errado tenta denovo !")
    resposta=int(input("qual é o numero secreto?"))


print("boa acertaste o numero!!")
quere=input("queres fazer outro jogo?")
if quere =="sim":
    a=input("sabes os multiplos do numero secreto??")
    if a=="não":
        for x in range(nsecret,51,nsecret):
            print(x)
