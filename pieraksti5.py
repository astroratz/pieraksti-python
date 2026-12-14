# VERSIJU VADĪBAS PAMATI

    # Versiju vadības sistēma ir rīks kas sagrlabā katru projeckta izmaiņu vēsturi, ļauj atgriezties pie iepriekšējām versijām, salīdzināt izmaiņas, 
    # atjaunot iepriekšējās versijas un sadarboties ar citiem cilvēkiem.
# Repozitorijs - projekta mape ar visu kodu, failiem, un pilnu izmaiņu vēsturi. 
# Commit: viens saglabāts darba posma momentuzņēmums

# Branch - atsevišķa projekta darba versija, kas ļauj strādāt pie dažādām projekta daļām vienlaicīgi.
# Checkout - pārslēgšanās starp dažādām projekta versijām vai filiālēm.
# Merge - izmaiņu apvienošana no viena zara atpakaļ galvenajā zarā, kad izmaiņas ir pabeigtas un pārbaudītas.

    # Branch palīdz testēt lietas, pirms tās tiek apvienotas ar galveno projektu. Tas ļauj izstrādātājiem strādāt pie dažādām funkcijām vai labojumiem neatkarīgi viens no otra,
    # un pēc tam apvienot izmaiņas, kad tās ir gatavas.

# BEZ VERSIJU VADĪBAS   |    AR GIT SISTĒMU 
# Spēle.py              |    Viena mape 
# Spēle2.py             |    Vēsture
# Spēle3.py             |    Drošiba
# SpēleLABOTS.py        |     Zari
 
# Lai izveidotu branch un uz to pārietu izmanto komandu: git checkout -b/-c branch_nosaukums

# The first method to combine work that we will examine is git merge. Merging in Git creates a special commit that has two unique parents.

# Make a new branch called bugFix
# Checkout the bugFix branch with git switch bugFix
# Commit once
# Go back to main with git switch main
# Commit another time
# Merge the branch bugFix into main with git merge

# Checkout a new branch named bugFix
# from py_compile import main
# Commit once
# Go back to main and commit again
# Check out bugFix again and rebase onto main