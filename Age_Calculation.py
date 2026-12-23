#Age Calculation python program
import datetime

def age_calculation(yyyy,mm,dd):
    current_date = datetime.datetime.now().date()
    birth = datetime.date(yyyy,mm,dd)
    age_calculation = int((current_date - birth).days/365)
    result