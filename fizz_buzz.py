#dibagi 3 fizz, dibagi 5 buzz, dibagi 3 dan 5 fizzbuzz

def fizz_buzz(input): 
    if(input % 3 == 0 and input % 5 == 0):
        return "fizzbuzz"
    if(input%3 ==0):
        return "fizz"
    if(input%5==0):
        return "buzz"
    return input

print(fizz_buzz(14))

