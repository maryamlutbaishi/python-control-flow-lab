# Exercise 1: Vowel or Consonant:

def check_letter():
    Vowel=input("write the letter:").lower()
    for letter in Vowel:
        if letter=="a" or letter=="e" or letter=="i"or letter=="o"or letter=="u":
            print(f"The letter {Vowel} is a vowel.")
        else:
            print(f"The letter {Vowel} is a consonant")
    
        
# check_letter()

# Exercise 2: Old enough to vote?:
def check_voting_eligibility():
    age=int(input("Please enter your age: "))
    if age!=int:
        print("no negative numbers")
    elif age>=21:
        print("you can vote")
    else:
        print("you are not old enough to vote")

# check_voting_eligibility()

# Exercise 3: Calculate Dog Years:
def calculate_dog_years():
    dogAge=int(input("Input a dog's age: "))
    if dogAge==1 or dogAge==2:
        dogYear=dogAge*10
        print(f"The dog's age in dog years is {dogYear}")
    else:
        dogYear=(dogAge-2)*7+(2*10)
        print(f"The dog's age in dog years is {dogYear}")
# calculate_dog_years()

# Exercise 4: Weather Advice:
def weather_advice():
    itIsCold=input("it is cold (yes/no)").lower()
    itIsRaining=input("it is raining (yes/no)").lower()
    if itIsCold=="yes" and itIsRaining=="yes":
        print("Wear a waterproof coat.")
    elif itIsCold=="yes" or  itIsRaining=="no":
        print("Wear a warm coat.")
    elif  itIsCold=="no" or itIsRaining=="yes":
        print("Carry an umbrella.")
    elif  itIsCold=="no" and  itIsRaining=="no":
        print("Wear light clothing.")
    
weather_advice()

# Exercise 5: Fizz Buzz:
def fizz_buzz():
    for i in range(1,50):
        if i%3 ==1:
            print("Fizz")
        elif i%5 ==1:
            print("Buzz")
        else:
            print("FizzBuzz")
fizz_buzz()
