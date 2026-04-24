weather = (0, 1, 1, 0, 0, 1, 0, 1)
sunny = 0
rainy = 0
for i in range(0, 8):
    if (weather[i]==0):
        rainy+=1
    else:
        sunny+=1
print(sunny, rainy)
if (sunny>rainy):
    print("Good weather!")
elif (sunny==rainy):
    print("It's a bit cloudy!")
else:
    print("Bad weather!")