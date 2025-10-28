import pandas as pd
import re
def preprocess(data):

    #converting text file to dataframe
    pattern = "\d{2}/\d{2}/\d{2}, \d{1,2}:\d{2}\s?(?:am|pm) - "
    messages=re.split(pattern,data)[1:]
    date_time=re.findall(pattern,data)
    df = pd.DataFrame({'user-message':messages,'date_time':date_time})

    #converting date_time column's dtype to datetime
    df['date_time']=pd.to_datetime(df['date_time'],format="%d/%m/%y, %I:%M %p - ")

    #adding user and message info
    users=[]
    messages=[]
    for message in df['user-message']:
        entry=re.split("([\w\W]+?):\s",message)
        if entry[1:]:
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append("group_notification")
            messages.append(entry[0])
    df['users']=users
    df['messages']=messages
    df.drop(columns=['user-message'],inplace=True)

    #adding day year month column
    df['year']=df['date_time'].dt.year
    df['month']=df['date_time'].dt.month
    df['day']=df['date_time'].dt.day
    df['hour']=df['date_time'].dt.hour
    df['minute']=df['date_time'].dt.minute
    df['month_name']=df['date_time'].dt.month_name()
    df['date']=df['date_time'].dt.date
    df['day_name']=df['date_time'].dt.day_name()

    #adding period column
    period=[]
    for hour in df['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour+1))
        else:
            period.append(str(hour) + "-" + str(hour+1))
    df['period']= period

    return df
