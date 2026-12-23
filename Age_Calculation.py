#Age Calculation python program
import datetime

def age_calculation(yyyy,mm,dd):
    current_date = datetime.datetime.now().date()
    birth = datetime.date(yyyy,mm,dd)
    age_calculation = int((current_date - birth).days/365)
    result = f"The age is {age_calculation}"
    print(result)
age_calculation(2001,11,6)


