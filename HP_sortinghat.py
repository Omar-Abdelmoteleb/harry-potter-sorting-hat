# houses as variables 

Gryffindor = 0
Ravenclaw = 0
Hufflepuff = 0
Slytherin = 0



# first question

print("do you like")
print("1) dawn")
print("2) dust")
choice_1 = int(input("choice 1-2:"))

if choice_1 == 1:
    Gryffindor = Gryffindor +1
    Ravenclaw  = Ravenclaw +1

elif choice_1 == 2:
    Hufflepuff = Hufflepuff +1
    Slytherin = Slytherin +1
else:
    print("wrong input")

#________________________________________________________________________________

# second question

print("when you are dead what do you want people to remember you with")
print(" 1) The Good")
print(" 2)The Great")
print("3) The Wise")
print("4) The Bold")
choice_2 = int(input("choice 1-4:"))
if choice_2 == 1:
    Hufflepuff = Hufflepuff +2

if choice_2 == 2:
   Slytherin = Slytherin +2

if choice_2 == 3:
   Ravenclaw = Ravenclaw +2

if choice_2 == 4:
   Gryffindor = Gryffindor +2
else:
    print("wrong input")

#________________________________________________________________________________

#  third question

print(" Which kind of instrument most pleases your ear?")
print("1) The violin")
print("2) The trumpet")
print("3) The piano")
print(" 4) The drum")
choice_3 = int(input("choose 1-4:"))
if choice_3 == 1:
    Slytherin = Slytherin +4

if choice_3 == 2:
    Hufflepuff = Hufflepuff +4

if choice_3 == 3:
    Ravenclaw = Ravenclaw +4

if choice_3 == 4:
    Gryffindor = Gryffindor+4

else:
    print("wrong input")


 #________________________________________________________________________________

 # your house

if Gryffindor >=  Ravenclaw      and Gryffindor>= Hufflepuff and Gryffindor>= Slytherin:
  print('🦁 Gryffindor!')
elif Ravenclaw>= Hufflepuff  and Ravenclaw       >= Slytherin:
  print('🦅 Ravenclaw!')
elif Hufflepuff >=   Slytherin:
  print('🦡 Hufflepuff!')
else:
  print('🐍 Slytherin!')