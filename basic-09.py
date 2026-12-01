var1 = 100
if (var1 == 100): print("var1 is 100")
print("Good bye!")

var2 = 80
if (var2 == 80): 
    print("var2 is 80")
print("Good bye!")

pw = input("請輸入密碼: ")
#if (pw == 1234):        # input() 會將輸入的資料型態轉為字串(str)，所以要比對的密碼也要是字串
if (pw == "1234"):
    print("Welcome!")
else:
    print("Error")

