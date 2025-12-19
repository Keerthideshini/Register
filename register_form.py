import streamlit as st
import sqlite3


conn = sqlite3.connect("user,db", check_same_thread=False)

cursor = conn.cursor()


cursor.execute("""CREATE TABLE IF NOT EXISTS
                 users(name TEXT PRIMARY KEY,password TEXT)""")
conn.commit()

choice=st.sidebar.selectbox("menu",["LOGIN","REGISTRATION"])
if choice=="REGISTRATION":
    name=st.text_input("USERNAME")
    password=st.text_input("PASSWORD",type="password")

    if st.button("REGISTRATION"):
        cursor.execute("""INSERT INTO users(name,password)VALUES(?,?)""",
                       (name,password))
                    
        conn.commit()
        st.balloons()
if choice =="LOGIN":
    name=st.text_input("USERNAME")
    password=st.text_input("PASSWORD",type="password")
    if st.button("LOGIN"):
        cursor.execute("""SELECT * FROM users WHERE
        name=? AND password=?""",(name,password))
        result=cursor.fetchone()
        if result:
            st.success("Login successful")
            st.balloons()
        else:
            st.error("Invalid")
