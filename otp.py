
correct_otp =1234
print ("___ LOGIN IN OTP____")
for attempt  in range(0,4):
    user_input =int(input(f"attempt:{attempt},enter otp :"))
    if user_input==correct_otp:
       print("login successfully")
       break
    else:
       print("incorrect otp :try angain!")
else :
    print(" maximum attempt is reached. accountis locked")       
