import datetime

SPACING = 4

days_in_month = {
    1:31,
    2:[28,29],#on leap year, increase to 29 (if yr%4 == 0)
    3:31,
    4:30,
    5:31,
    6:30,
    7:31,
    8:31,
    9:30,
    10:31,
    11:30,
    12:31
}

def align_with_zeroes(v):
    return f"{f"{v:02}":>3}"

def if_now(date, string):
    today = datetime.date.today()
    if today == date:
        #print("today")
        return f"{"\033[92m"}{string}{"\033[0m"}"
    else:
        return string

def print_month(mon, yr):
    """mon = 01-12"""
    if type(mon) == int or (int(mon) <= 12 and int(mon) >= 1):
        if type(yr) == int or type(int(yr)) == int:
            starting_day_obj = datetime.date(int(yr), int(mon), 1)
            #print month & year
            print(f"{starting_day_obj.strftime("%B %Y"):^22}")
            #week = row
            #identify starting day number
            starting_day_weekday = starting_day_obj.strftime("%w") #0,1...6 sun,mon,...sat
            
            no_of_days = days_in_month[mon]
            if type(no_of_days) != int:
                if yr%4==0:
                    no_of_days = no_of_days[1]
                else:
                    no_of_days = no_of_days[0]
            #print(f" has {no_of_days} days.")
            
            #print(starting_day_weekday, type(starting_day_weekday))
            if starting_day_weekday == "0":
                starting_day_weekday = "7"
            print("   "*(int(starting_day_weekday)-1), end="")
            for day in range(1,no_of_days+1):
                date = datetime.date(int(yr), int(mon), day)

                if date.strftime("%w") == "0":
                    #print("   "*6)
                    print(if_now(date, str(align_with_zeroes(day))))
                    #print(date.strftime("%w"))
                else:
                    print(if_now(date, str(align_with_zeroes(day))), end="")
                    #print(date.strftime("%w"))
            print("\n")


    else:
        print("Invalid month")
        return False

"""for y in (2008,2009):
    for x in range(1,12+1):
        print_month(x,y)


for m in range(1,1+12):
    print_month(m,2026)"""

if __name__ == "__main__":
    print_month(int(datetime.date.today().strftime("%m")), int(datetime.date.today().strftime("%Y")))
