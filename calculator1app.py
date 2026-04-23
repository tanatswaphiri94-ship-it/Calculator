#tryout
# menu =int(input('enter num'))
# num=int(input('enter num: '))
# num1=int(input('enter num :'))

# while True:
#     if menu == 5:
#         break
#     elif menu == 1:
#         sum= num+num1
#         print (sum)
#     elif menu ==2:
#         result = num*num1
#         print (result)
#     elif menu ==3:
#         div = num/num1
#         print(div)
#     elif menu ==4:
#         sub= num-num1
#         print(sub)
#     else:
#         print('invalid entry') 


#LIST OF OPERATIONS THAT A USER SHOULD KNOW ABOUT

operations = ['1.Addition' ,
              '2.Multiplication',
              '3.Division',
              '4.Subtraction',
              '5.Exit']
for operation in operations:
    print(f'operation in {operation}')

    

# the functions of each operation.
def add(a,b):
    return a+b

def multiply (a,b):
    return a*b

def division(a,b):
    if b==0:
        return 'can not divide by 0'
    return a/b
      
def subtract (a,b):
    return a-b

#the use of while loop for every operation(to continue operation)
while True:
# the use of try and except inorder too notify user when an error has occured
    
    try: 
        menu = int(input('choose from 1-5: '))
    except ValueError:
        print('please enter number only in range 1-5: ') 


    if menu == 5:
        print('Goodbye')
        break  


   #the use of try and except to notify user on the actual values to use 
    try:
        num=float(input('enter a number: '))
        num1=float(input('enter a number: '))
    except ValueError:
        print('invalid ,use digits only: ')

#calculation of each operation
    if menu == 1:
        sum = num+num1 
        print (f'the tottal of two numbers is: {sum}')  
    elif menu == 2 :
        result= num*num1
        print(f'the multiplication of num and num 1 is: {result}') 
    elif menu == 3:
        try :
            div=num/num1
            print(f' the result of num divided by num1 is: {div}')
 #notify the users that a number can nit be divisible by 0 thus zero division error           
        except ZeroDivisionError: 
            print('can not divide by zero')
    elif menu == 4:
        sub=num-num1
        print(f'the difference between num and num1 is: {sub}')
    else:
        print ('invalid option')
        





 
    
