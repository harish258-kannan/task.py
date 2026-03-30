def create_user(name, age, role):                
    user = {                                     
        "name": name.title(),                    
        "age": age,                              
        "role": role.title()                     
    }
    return user                                  


users = []                                       

# Adding users
users.append(create_user("harish", 22, "developer"))
users.append(create_user("kumar", 25, "tester"))

# Print all users
for user in users:                               
    print(user)   



def calculate_total(*numbers):                   
    total = sum(numbers)                         
    avg = total / len(numbers) if numbers else 0 
    return total, avg                            


result = calculate_total(10, 20, 30, 40)         
print("Total:", result[0])                       
print("Average:", result[1])



def system_config(**settings):                   
    for key, value in settings.items():          
        print(f"{key}: {value}")                 


system_config(mode="debug", version="1.0")



def factorial(n):                                
    if n < 0:                                    
        return "Error: Negative number!"         
    elif n == 0 or n == 1:                       
        return 1                                 
    else:
        return n * factorial(n - 1)             

print(factorial(5))                             
print(factorial(-2)) 





def square_generator(n):                         # Generator function
    for i in range(n):                           # Loop till n
        yield i ** 2                             # Yield square (no storage)


# Normal list
squares_list = [i ** 2 for i in range(5)]        
print("List:", squares_list)                     
print("Type of list:", type(squares_list))       

# Generator
gen = square_generator(5)                        
print("Generator:", list(gen))                   
print("Type of generator:", type(gen)) 






try:
    numerator = int(input("Enter numerator: "))      
    denominator = int(input("Enter denominator: "))  

    result = numerator / denominator                
    print("Result:", result)

except ZeroDivisionError:                          
    print("Error: Cannot divide by zero!")

except ValueError:                                 
    print("Error: Invalid input!")

finally:
    print("Program Completed") 





# Writing to file
file = open("team_data.txt", "w")               

file.write("Name: Harish, Age: 22, Role: Dev\n")  
file.write("Name: Kumar, Age: 25, Role: Tester\n")

file.close()                                   


# Reading file
file = open("team_data.txt", "r")             

content = file.read()                          
print(content)                                 

print("File closed?", file.closed)              

file.close()                                   

print("File closed after closing?", file.closed)                     