# ar for ciklu var atri un efektīvi visu izprintēt
# vardi = ["anna", "marija", "linda"]
# for vards in vardi:
    # print(vards) - tiks izprintēti visi vārdi sarakstā vertikāli, katrs jaunā rindā
    # print(vards, end=" ") - tiks izprintēts saraksts ar visiem vārdiem horizontāli, atdalīti ar atstarpi
# atzimes = [7,8,9,10]
# for atzime in atzimes:
    # print(f"Atzime: {atzime}") - tiks izprintēts saraksts
# vards = "python" 
# for burts in vards:
    # print(burts) - tiks izprintēti visi burti vārda

# skaitli = [1,2,3,4,5]
# summa = 0
# for skaitlis in skaitli:
    # summa = summa + skaitlis
# print(f"Summa: {summa}")
# print(f"Summa: {sum(skaitli)}") - šī ir īsāka versija, kas izrēķina summu

# range(5) - izveido sarakstu ar skaitļiem no 0 līdz 4 
# range(1, 6) - izveido sarakstu ar skaitļiem no 1 līdz 5 
# range(10, 0, -1) - izveido sarakstu ar skaitļiem no 10 līdz 1 (ar soli -1) 
    # range(stop) 
    # range(start, stop)
    # range(start, stop, step)

# while cikls - kamēr nosacījums ir patiess, tikmēr izpilda kodu 
# while nosacijums:
    # kods 

#    Darbība                                  Svarīgi!
# 1) Pārdbauda nosacījumu                  1) Nosacījumam kādreiz jābūt False, lai cikls beigtos
# 2) Ja tas ir true, izpilda kodu          2) Pretējā gadījumā - bezgalīgs cikls
# 3) Atgriežas pie 1. punkta               3) Parasti mainīgais tiek mainīts ciklā
# 4) Ja nosacījums ir false, cikls beidzas

# while ir jādefinē mainīgais, kas tiek pārbaudīts nosacījumā, pirms cikls sākas
# i = 1 
# while i <= 5:
    # print(i) - mūžīgs cikls, jo i nemainās

# i = 1
# while i <= 5:
    # print (i)
    # i = i + 1 - mainīgais tiek palielināts par 1, līdz tas sasniedz 5, tad cikls beidzas

# atbilde = ""
# atbildes = ["jā", "JĀ", "Jā", "jĀ"]


# break - pārtrauc ciklu, neatkarīgi no nosacījuma
# continue - pārtrauc cikla iterāciju un pāriet pie nākamās iterācijas, neatkarīgi no nosacījuma
     # iterācija - cikla darbības izpilde, kas notiek vienu reizi
