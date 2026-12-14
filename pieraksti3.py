# vardi = ["anna", "marija", "linda"]
# vardi[1] = "marta"
# tagad izmetīs = ["anna", "marta", "linda"]
# Pirmais elements ir 0 tāpēc, ka Python skaita no 0, nevis no 1. Tātad, ja vēlies nomainīt otro elementu, tad jānorāda indekss 1.

# atzimes = [7,8,9,10]
# atzimes[2] = atzimes[0] + 1

# len izrēķina elementu skaitu sarakstā

# sum(saraksts) - visu elementu summa
# max(saraksts) - lielākais elements sarakstā
# min(saraksts) - mazākais elements sarakstā
# sum(saraksts) / len(saraksts) - vidējā vērtība sarakstā

# count() - atgriež norādītās vērtības elementu skaitu
    # sarakts.count(elements)
# raandom.shuffle() - saujauc sarakstu
    # print(saraksts)
    # random.shuffle(saraksts)

# insert(0, x) - ievieto elementu x pozīcijā i (pārējie pabīdās)
# remove(x) - izdzēš pirmo elementu ar vērtību x
# pop() / pop(i) - izdzēš pēdējo elementu vai elementu ar indeksu i
# x in saraksts - true vai false: vai x ir sarakstā

# KĻŪDAS::
    # Insert("maize", 0) - pozīcija ir pirmais arguments: insert(0, "maize")
    # remove() ar elemntu kura nav sarakstā - izmetīs kļūdu
