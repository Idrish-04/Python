def add_two_number(para1,para2):
    return para1+para2
print(add_two_number(1,2))
#3
def add_all_num(*arg):
    for i in arg:
        if not isinstance(i,(int,float)):
            return "Error"
    return sum(arg)
print(add_all_num(1,2,3,4,5,"al"))
#4 c to f
def convert_celsius_to_farenheit(celsius):
    return ((celsius*9/5)+32)
print(convert_celsius_to_farenheit(102.22))
#season
def check_season(month):
    month=month.lower()
    if month in ["december", "january", "february"]:
        return "Winter"
    elif month in ["march", "april", "may"]:
        return "Spring"
    elif month in ["june", "july", "august"]:
        return "Summer"
    elif month in ["september", "october", "november"]:
        return "Autumn"
    else:
        return "Invalid month"
    
print(check_season("june"))