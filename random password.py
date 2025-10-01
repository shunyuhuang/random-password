import random

print("歡銀使用密碼產生器~")
upper_num=int(input("請問需要幾個大寫英文字母"))
lower_num=int(input("請問需要幾個小寫英文字母"))
num=int(input("請問需要幾個數字"))
sym=int(input("請問需要幾個符號"))

letters_upper = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J",
                 "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T",
                 "U", "V", "W", "X", "Y", "Z"]


letters_lower = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
                 "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
                 "u", "v", "w", "x", "y", "z"]


numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "-", "+"]


password=""

i=0

while i <upper_num:
    password += letters_upper[random.randint(0,len(letters_upper)-1)]
    i += 1
    
i=0

while i <lower_num:
    password += letters_lower[random.randint(0,len(letters_lower)-1)]
    i += 1
    
i=0

while i <num:
    password += numbers[random.randint(0,len(numbers)-1)]
    i += 1
    
i=0

while i <sym:
    password += symbols[random.randint(0,len(symbols)-1)]
    i += 1
    
print(password)

#打亂

password_list = list(password)

random.shuffle(password_list)

new_password=""

for char in password_list:
    new_password += char
    
print(new_password)
