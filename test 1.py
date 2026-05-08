Initial_bill = 0
Customers = 10

Appetizers = 15.50
First_Courses = 20.30
Second_Courses = 17.50
Desserts = 10.80

Initial_bill += Appetizers + First_Courses + Second_Courses + Desserts
print('Total to be paid = ', Initial_bill)

Tips = Initial_bill * 0.25
print('Total tip amount = ', Tips)

Tips = round(Tips, 2)
print('Total tip amount = ', Tips)

Initial_bill = Initial_bill / 10
print('Price per person = ', Initial_bill)
Initial_bill = round(Initial_bill, 2)
print('Rounded price per person = ', Initial_bill)

Tips = Tips / 10
Tips = round(Tips, 2)
print('Tip amount per person = ', Tips)

Final_bill = Initial_bill + Tips
print('Grand total per person = ',Final_bill )
