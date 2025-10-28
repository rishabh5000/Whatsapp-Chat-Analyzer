import streamlit as st
import preprocessor
import func
from matplotlib import pyplot as plt
import seaborn as sns

#side bar code
st.sidebar.title("Whatsapp Analyzer !")
#file upload input code
uploaded_file = st.sidebar.file_uploader("Choose a file")
#preprocessor code
if uploaded_file is not None: 
    #copying file data in varaible and decoding to send to function
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)

    #all users names
    users_list = func.user_list(df)
    selected_user = st.sidebar.selectbox("Show Analysis wrt",users_list)

    #if sidebutton pressed
    if st.sidebar.button("Show Analysis"):

        # showing Stats
        st.title("User Statistics")
        no_messages,no_media,no_words,no_links = func.fetch_stats(selected_user,df)

        col1,col2 = st.columns(2)

        with col1:
            st.header("No. of Messages")
            st.title(no_messages)
        with col2:
            st.header("Media Share")
            st.title(no_media)
        
        col3,col4 = st.columns(2)

        with col3:
            st.header("No. of Words")
            st.title(no_words)
        with col4:
            st.header("Links Share")
            st.title(no_links)

        st.divider()


        #montly timeline
        st.title('Monthly Timeline')

        if selected_user != "Overall":
            df_new = df[df['users'] == selected_user]
        else:
            df_new = df
        #grouping wrt to year and month
        timeline = df_new.groupby(['year','month','month_name']).count()['messages'].reset_index()
        #merging year and month
        time = []
        for i in range(timeline.shape[0]):
            time.append(str(timeline['month_name'][i]) + "-" + str(timeline['year'][i]))
        timeline['time']=time

        fig,ax = plt.subplots()
        ax.plot(timeline['time'],timeline['messages'])
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        st.divider()


        #daily timeline
        st.title('Daily Timeline')
        timeline_daily = func.daily_activity(selected_user,df)
        fig,ax = plt.subplots()

        ax.plot(timeline_daily['date'],timeline_daily['messages'],color="blue")
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        st.divider()

        #Activity Maps

        st.title('Activity Map')
        col1,col2 = st.columns(2)

        with col1:
            #weekly activity
            fig,ax = plt.subplots()
            st.text("Most Busy Day")
            activity_weekly = func.weekly_activity(selected_user,df)
            ax.bar(activity_weekly.index,activity_weekly.values,color="purple")
            plt.xticks(rotation='vertical')
            st.pyplot(fig)
        with col2:
            #montly_activity
            fig,ax = plt.subplots()
            st.text("Most Busy Month")
            activity_monthly = func.monthly_activity(selected_user,df)
            ax.bar(activity_monthly.index,activity_monthly.values,color="orange")
            plt.xticks(rotation='vertical')
            st.pyplot(fig)

        st.divider()

        #Weekly Activity Heat Map
        st.title('Weekly Activity Map')
        fig,ax = plt.subplots()
        heatmap_df = func.heatmap_func(selected_user,df)
        ax = sns.heatmap(heatmap_df.pivot_table(index='day_name',columns='period',values='messages',aggfunc='count').fillna(0))
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
        
        st.divider()

        # showing Most Active Users
        if selected_user == "Overall":
            st.title("Most Active User")
            fig,ax = plt.subplots()
            user_activity,prec_df = func.active_users(df)

            col1,col2 = st.columns(2)

            with col1:
                ax.bar(user_activity.index,user_activity.values,color="red")
                plt.xticks(rotation='vertical')
                st.pyplot(fig,use_container_width=True)
            with col2:
                st.dataframe(prec_df,use_container_width=True)
            st.divider()

        # showing most common words
        mcw_df = func.most_common_words(selected_user,df)
        st.title("Most Common Words")
        fig,ax = plt.subplots()

        ax.barh(mcw_df[0],mcw_df[1],color="green")
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        st.divider()

        #emoji analysis
        st.title('Emoji Analysis')
        emoji_df = func.emoji_func(selected_user,df)
        st.dataframe(emoji_df,use_container_width=True)

        st.divider()
        st.write("Thank You !")