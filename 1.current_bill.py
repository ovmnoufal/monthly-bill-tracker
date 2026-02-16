import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

month=[]
bill=[]
print('How many months bills do you need?')
nim=int(input('enter your month:'))
for i in range(nim):
    month_name=(input(f"Enter your month {i+1} name:"))
    bill_amount=int(input(f'Enter your {month_name} bill:'))
    month.append(month_name)
    bill.append(bill_amount)
df=pd.DataFrame(
    {
        'month':month,
        'bill':bill
    }
)
bill_arry=np.array(bill)
higher_bill_month=month[np.argmax(bill_arry)]
higher_bill_amount=np.max(bill_arry)
lower_bill_month=month[np.argmin(bill_arry)]
lowest_bill_amount=np.min(bill_arry)
total_y_bill=np.sum(bill_arry)

plt.bar(df['month'],df['bill'])
plt.title('Monthly Current Bill Tracker')
plt.xlabel('month')
plt.ylabel('bill amount')
plt.show()

plt.pie(df['bill'],labels=df['month'])
plt.title('Montly Current Bill Chart')
plt.show()
print()
print('------Current Bill Summery------')
print('Top Bill Month:',higher_bill_month)
print('Top Bill Amount:',higher_bill_amount)
print()
print('Low Bill Month:',lower_bill_month)
print('Low Bill Amount:',lowest_bill_amount)
print()
print('Total Year Bill Paid:',total_y_bill)