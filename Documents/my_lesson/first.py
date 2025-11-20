#a = int(input("how old are you; Quel est ton age"))
#b = int(input("how old is your boyfriend"))
#print("The age of my Boyfriend is",a)
#print("my Boyfriend is",b, "years old")

#a = int(input("saisie un nombre paire"))
#b = int(input("entrer un nombre impaire"))
#c = b-a
#print("The answer is",c)
#a = int(input("my class is starting at:"))
#print("our first lesson is CODE")
#print("-----------------")
#print("CODE")
#print("Introduction")
#print("Code is -----------------------------------------------------------------------------------------------------")
#print("And we will stopp here")
#b = int(input("my class is closing by:"))
#x = 13
#resultat = x+2
#resultat = resultat*2
#print("resultat")
#print("          D E A R        E M M A        ")
#print("             The Oracle,2017            ")
#print("Walking up every day to that goddamnshrilling tea kettle shooting steam into our kitchen,adding to the ever-growing smear on the celling. You're always there, rushing to grabthe handle and turn off the store before it wakes me, but you're never quick enough. You see me and smile, offering a cup of green herbal that i never refuse and also never drink. I pour it down the sink when you leave. I wash my mugand yours and listen to the gravel crunching beneath the tires as you pull from the curb.")
#print("      Tomorrow.Tomorrow, I'll do it.")
#if x == 0 :
#f = 1
#else
#f = (exp(x)-1)/x
#end
#y == exp(x)
#variable
#""" variable are words or letters assigned to a function
#"""
#x = "Petra"
#y = "Peter"
#z = y + x
#print(z)
#a = "daddy "
#b = "is "
#c = "hungry."
#d = a+b+c
#print(d)
#x1 = "600"
#x2 = "500"
#y = x1 + x2
#print(y)
#prenom = input("what is your lovely name")
#nom = input("what is your name")
#age = input("how old are you")
#profession = input("what do you do")
#print("My name is"+ prenom, nom,"I am", age,"ans", "Je suis", profession)
birth_year = int(input("ton annee de naissance"))
corrent_year = int(input("l'annee presente"))
age = corrent_year-birth_year
print("j'ai ", age, "ans")
## now we do  conditionnal statement// if, else, elseif
#age = int(input("Enter your age"))
#if age<22:
#    print("You are a baby girl")
#else:
 #   print("You are a big girl")
#moyenne = float(input("Enter your moy"))
#if moyenne<10:
 #   print("you fail")
#else:
#    print("you pass")    
#exercise: a = 80, b = 60, c = 50 d = 40 e = 30, f = <30
#write to print the grade acording to the result. if he Sscore 80 - 100 print A
#B = 60-79,C= 59-50, D=49-40, E=39-30,F= LESS THAN 30 I.E 30 TO ZERO
#a = input("What is your full name :")
#b = input("In which class are you : ")
#score = int(input("Enter your score:"))
#print("En classe de",b)
#if score>=80<=100:
    #print("you get A")
   #elif score>=60<=79:
    #print("you get B")
   # print("Mention très bien")
#elif score>=50<=59:
    #print("you get C")
   # print("Mention bien")
#elif score>=40<=49:
    #print("you get D")
   # print("Mention assez bien")
#elif score>=30<=39:
   # print("you get E")
    #print("Mention passable")
#else: 
    #print("you get F") 
   # print("Ajourner") 
        #if 60<=score<80:
            #print("B")
            #else
               #if 50<=score<60:
                   #print("C")
               #else
            #if 40<=score<50
                #print("D")
         #else
    #if 30<=score<40
            #print("E")
#else 
     #print("F")
#a = input("Entrer votre nom:")
#b = input("Entrer le parcours que vous désirez faire:")
#c = int(input("Entrer votre numéro de carte:"))
#d = int(input("Entrer votre moyenne:"))
#if d>=12<=20:
   # print("faites votre choix de spécialité")
#else:
    #print("Demande rejetée")

#def addition_q(a,b):
   # result = a + b
   # print("Hello Il y a addition", result)
#addition_q(8,9)

#def sou_p(c,d):
    #result = c - d
    #print("hi i'm soustraction", result)
#sou_p(9,7)

#def mult_r(e,f):
    #result = e * f
    #print("hello sir multiplication", result)
#mult_r(3,5)    

#def div_s(g,h):
   # result = g / h
    #print("i'm division", result)
#div_s(12,4)    

#def puis_t(i,j):
    #result = i ** j
    #print("sir puissance", result)
#puis_t(2,3)    

def add(a,b):
    return(a+b)
def subtract(a,b):
    return(a-b)
def multiply(a,b):
    return(a*b) 
def exponent(a,b):
    return(a**b)
def divide(a,b):
    if b == 0:
        return "Cannot divide by zero"
    return(a/b) 
def floor_divise(a,b):
    if b == 0:
        return "cannot divide by zero"  
    return(a//b) 
def modulus(a,b):
    return(a%b)             
x=float(input("enter the first number here"))
y=float(input("enter the second number here"))
op = input("Enter operation(+,-,*,**,/,//,%):")
if op == '+':
    result = add(x,y)
elif op == '-':
    result = subtract(x,y)
elif op == '*':
    result = multiply(x,y) 
elif op == '**':
    result = exponent(x,y)
elif op == '/':
    result = divide(x,y)
elif op == '//':
    result = floor_divise(x,y)  
elif op == '%':
    result = modulus(x,y)     
else:
    result = "Invalid operation"
print("Result:", result)    
#print("The addition is:",huit(x,y))
#print("The soustraction is:",sub_c(x,y))
#print("The multiplication is:",mult_r(x,y))
#print("The division is:",div_s(x,y))

#from tkinter import *
#def calculate():
    #try:
         #result = eval(entry.get())
         #entry.delete(0, END)
         #entry.insert(0, result)
    #except:
         #entry.delete(0, END)
         #entry.insert(0,"error")

#def clear():
     #entry.delete(0, END)

#root = Tk()
#root.title("Calculatrice")
#.resizable(False,False)

#entry = Entry(root,width=30,borderwidth=5)
#entry.pack(side=TOP,padx=10, pady=10)

#buttons = [
   # "1","2","3","+",
   # "4","5","6","-",
   # "7","8","9","*",
    #"0",".","=","/",
    #"Effacer","Quitter"
#]
#button_frame = Frame(root)
#button_frame.pack(side=TOP,padx=10,pady=10)
##r=0
#c=0
#for button in buttons:
##    if button == "=":
#        cmd = calculate
#     elif button == "Effacer" :
#        cmd = clearelif button == "Quitter" :
##        cmd = root.Quitterelse:
#        cmd =lambdax=button: entry.insert(END, x)
#        Button(button_, text=button, width=7, height=3, command=cmd).grid(row=r,column=c,padx=5,pady=5)
#c+=1
#if c > 3:
##    c=0
#    r+=1
#    root.mainloop()
nom = input("my name is")
kkk = input("i'm a")
print("i'm ",nom +kkk)



