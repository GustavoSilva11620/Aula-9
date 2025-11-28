a=int(input("o seu fim "))
divisores=0

for x in range(1,a+1,1):
    if a % x==0:
        print(x)
        divisores=divisores+1
            #if nao pode estar aqui por causa da ordem ser errada !
if divisores<=2 :
    print(f"o numero {a} é primo e foi dividido {divisores} vezes")
else:
    print(f"o numero {a} nao é primo E FOI DIVIDIDO {divisores}vezes ")
#ordem é importante, se algo der errado por nao aparecer, pode ser a ordem

#for x in range(1,a+1,1):
 #   if a % x==0:
  #      print(x)
   #     divisores=divisores+1
    #    if divisores == 2:
     #       print(f"o numero {a} é primo")             <---ISTO ESTA  ERRADO :P
      #  else:
       #     print(f"o numero {a} nao é primo ")

