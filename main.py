import time

#T will be an integer
def countdown(t):
    #While T is not 0 or false
    while t:
        #define mins and secs
        mins, secs = divmod(t, 60)
        #Format shall be exp. 12:30
        timer = '{:02d}:{:02d}'.format(mins, secs)
        print(timer, end='\r')
        time.sleep(1)
        t-=1
    print('Time is over!')


while True:
    t = input("Enter how long you want the timer to be in minutes?:\n")
    if t.isdigit():
        t = int(t)
        seconds_to_minutes = t * 60
        countdown(seconds_to_minutes)
        break
    else:
        print('try again, for realsies, just put in an integer')