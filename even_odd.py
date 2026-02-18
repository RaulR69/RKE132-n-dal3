#Programm palub kasutajal sisestada arvu. Kasutaja sisestab arvu. 
#Programm määrab, kas arv on paaris või paaritu, ja annab vastava tagasiside.

#Modulus (%)

from colorama import Fore


n = int(input("Sisesta arv: "))
# if n % 2 == 0:
#     print("Sisestatud arv on paaris.")
# else:   print("Sisestatud arv on paaritu.")

#ternary operator
# print("Sisestatud arv on paaris.") if n % 2 == 0 else print("Sisestatud arv on paaritu.")

match n % 2:
    case 0:
        print(Fore.GREEN + "Sisestatud arv on paaris.")
    case _: 
        print(Fore.RED + "Sisestatud arv on paaritu.")
        

