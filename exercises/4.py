inputString = "P@#yn26at^&i5ve"
leters = 0
digits = 0 
sumbol = 0
for char in inputString:
    if char.isalpha():
        leters += 1
    elif char.isdigit():
        digits += 1
    else:
        sumbol += 1
print("Letters:", leters)
print("Digits:", digits)
print("Symbols:", sumbol)