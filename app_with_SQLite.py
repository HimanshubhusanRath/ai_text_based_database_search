from dotenv import load_dotenv
import streamlit as st
import os
import sqlite3
import google.generativeai as google_genai
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

load_dotenv()
db_name = "students.db"

def get_model_response(question, prompt):
    model = "openai" # gemini / openai

    if model =="gemini":
        google_genai.configure(api_key=os.getenv('GOOGLE_GEMINI_API_KEY'))
        model=google_genai.GenerativeModel('gemini-1.5-pro-latest')
        # Generate the response
        response = model.generate_content([prompt, question]);
        return response.text        
    else:
        model = ChatOpenAI(model="gpt-3.5-turbo")
        messages = [
            SystemMessage(content=prompt),
            HumanMessage(content=question)
        ]
        # Generate the response
        response = model.invoke(messages)
        return response.content

# Function to retrieve query from the SQL database
def execute_sql(sql, db):
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    print("Executing SQL:", sql)
    cursor.execute(sql)
    rows = cursor.fetchall()
    conn.commit()
    conn.close()
    return rows


# Define the Prompt
prompt = '''
    Don't include \''' sql \''' in your response.

    And don't include any text in your response except the SQL. 
'''

st.set_page_config(page_title="I can fetch data using SQL")
st.header("Text to SQL Converter")
question = st.text_input("Enter question", key="input")
submit_btn = st.button("Ask")

if submit_btn:
    sql_response = get_model_response(question, prompt)
    print(sql_response)
    result = execute_sql(sql_response, db_name)
    # Show the result on page
    st.subheader("Result")
    for row in result:
        print(row)
        st.header(row)


