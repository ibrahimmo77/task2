length = int (input("Enter lenght of your passwrd= "))
import random 
print("your password = ")
for a in range (length):
   print(random.choice([0,1,2,3,4,6,7,8,9
                        ,"a","b","c","d","e","f","g","h","i","j","k","l","m","n","p","q","r","s","v","z","w","t","o","x",
                       "A","B","C","D","E","F","G","H","I","J","K","L","M","N","P","Q","R","S","V","Z","W","T","O","X",
                       "!","@","#","$","%","^","&","*","?","؟",">","<" ])
         ,end = "")