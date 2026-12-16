# Exercise 1: Workday vs. Day Off
# day = input("Mis päev on homme? (tööpäev/puhkepäev): ")
#
# if day == "tööpäev":
#     print("Ma lähen magama. Head ööd!")
# elif day == "puhkepäev":
#     print("Hurraa! Veel üks osa Netflixist!")
# else:
#     print("Vale väärtus!")

# Exercise 2: Financial Advisor
# print("Tere tulemast programmi 'Finantsnõustaja'!")
# print("Sinu isiklik nõustaja, kes ei tee emotsionaalseid oste.")
#
# money = int(input("Kui palju raha sul praegu on? "))
#
# if money < 2500:
#     print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
# elif money == 2500:
#     print("Palju õnne, saad osta uue iPhone'i!")
# else:
#     print("Saad osta iPhone'i ja veel jääb raha üle!")

# Exercise 3: Step Counter
goal = 10000
steps = int(input("Mitu sammu oled juba teinud?: "))

percent = (steps / goal) * 100
print(f"{percent}%")

if percent < 50:
    print("Alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli, oled peaaegu kohal!")
elif percent < 100:
    print("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled eesmärgi täitnud!")