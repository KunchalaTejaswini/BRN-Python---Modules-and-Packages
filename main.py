import calculator
import math
import random
import datetime
import pandas as pd
import greetings
import numpy as np

print(calculator.add(5, 3))
print(calculator.sub(10, 4))
print(calculator.mul(6, 7))

print(math.sqrt(16))
print(math.factorial(8))
print(math.pi)

print(random.randint(1, 10))
print(random.choice(["red", "blue", "green"]))

today = datetime.date.today()
now = datetime.datetime.now()

print("Today's date:", today)
print("Current time:", now) 

data = {"Name": ["A", "B"], "Age": [20, 22]}
df = pd.DataFrame(data)
print(df)

print(greetings.morning())
print(greetings.afternoon())
print(greetings.evening())

arr = np.array([10, 20, 30, 40])
print(arr)
print(type(arr))



from packages.account import create_account, check_balance
from packages.loan import apply_loan, loan_status

create_account("Tejaswini")
check_balance()
apply_loan()
loan_status()
