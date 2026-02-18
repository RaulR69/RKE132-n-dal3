
from colorama import Fore, Style

#Kirjuta programm, mis küsib kasutajalt tema lemmikvärvi ja seejärel väljastab selle põhjal tema temperamendi.
#punane - kirglik, energiline
#roosa - romantiline, tundlik
#roheline - rahulik, tasakaalukas
#sinine - usaldusväärne, rahulik
#muud - unikaalne ükssarvik

color = input("Siseta oma lemmikvärv: ").lower()

# if color == "punane":
#     print("Sinu temperament on kirglik ja energiline.")
# elif color == "roosa":
#     print("Sinu temperament on romantiline ja tundlik.")
# elif color == "roheline":
#     print("Sinu temperament on rahulik ja tasakaalukas.")
# elif color == "sinine":
#     print("Sinu temperament on usaldusväärne ja rahulik.")
# else:
#     print("Sa oled unikaalne ükssarvik.")

match color:
    case "punane":
        print(Fore.RED + "Sinu temperament on kirglik ja energiline." + Style.RESET_ALL)
    case "roosa":
        print(Fore.MAGENTA + "Sinu temperament on romantiline ja tundlik." + Style.RESET_ALL)
    case "roheline":
        print(Fore.GREEN + "Sinu temperament on rahulik ja tasakaalukas." + Style.RESET_ALL)    
    case "sinine":
        print(Fore.BLUE + "Sinu temperament on usaldusväärne ja rahulik." + Style.RESET_ALL)
    case _:
        print(Fore.CYAN + "Sa oled unikaalne ükssarvik." + Style.RESET_ALL)