
#kirjutada programm, mis küsib kasutajat nime ja tervitab teda nimepidi.

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljasta tervitust: "Hello, <eesnimi>!"
#Lõpp

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
#print("Hello, " + first_name + " " + last_name + "!")

#f-string
print(f"Hello, {first_name} {last_name}!")

#Tehke nii, et programm küsiks kasutajalt mitte ainult eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.