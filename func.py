import pandas as pd
import numpy as np
from urlextract import URLExtract
from collections import Counter
import emoji

#user list for selectbar
def user_list(df):
    list = df['users'].unique()
    list = list.tolist()
    list.remove('group_notification')
    list.insert(0,'Overall')
    return list


#fetching stats of particular_user and overall chats
def fetch_stats(selected_user,df):

    if selected_user != "Overall":
        df=df[df['users']==selected_user]
    #number of message
    no_messages=df.shape[0]

    #number of media
    df_media=df[df['messages']=="<Media omitted>\n"]
    no_media=df_media.shape[0]

    #number of words
    words=[]
    for message in df['messages']:
        words.extend(message.split())
    no_words=len(words)

    #number of links
    links=[]
    extract=URLExtract()
    for message in df['messages']:
        links.extend(extract.find_urls(message))
    no_links=len(links)

    return no_messages,no_media,no_words,no_links


#active user data 
def active_users(df):
    user_activity=df['users'].value_counts()
    perce_df=round((df['users'].value_counts()/df.shape[0]*100),2).reset_index().rename(columns={'count':'percentage','users':'name'})
    return user_activity,perce_df


#most common words by user and overall chat
def most_common_words(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['users']==selected_user]
    
    stop_hinglish = open('stop_hinglish.txt','r',encoding='utf-8')
    stop_words = stop_hinglish.read()

    temp = df[df['users'] != "group_notification"]
    temp = temp[temp['messages'] != "<Media omitted>\n"]

    words = []
    for message in temp['messages']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)
    most_common_df = pd.DataFrame(Counter(words).most_common(20))
    return most_common_df


#montly timeline user and overall
def monthly_activity(selected_user,df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]
    timeline = df.groupby(['year','month','month_name']).count()['messages'].reset_index()
        #merging year and month
    time = []
    for i in range(timeline.shape[0]):
        time.append(str(timeline['month_name'][i]) + "-" + str(timeline['year'][i]))
    timeline['time']=time
    return timeline


#daily timeline user and overall
def daily_activity(selected_user,df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]
    timeline = df.groupby(['date']).count()['messages'].reset_index()
    return timeline


#day wise activity
def weekly_activity(selected_user,df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]
    timeline = df['day_name'].value_counts()
    return timeline

# month wise activity
def monthly_activity(selected_user,df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]
    timeline = df['month_name'].value_counts()
    return timeline


#heat map function 
def heatmap_func(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]
    return df


#emoji data user particular overall
def emoji_func(selected_user,df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]
    emojis = []
    for message in df['messages']:
        emojis.extend([c for c in message if emoji.is_emoji(c)])
    emojis = pd.DataFrame(Counter(emojis).most_common(20)).rename(columns={0:'Emoji',1:'Count'})
    return emojis