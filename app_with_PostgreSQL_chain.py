from dotenv import load_dotenv
import streamlit as st
import os
import sqlite3
import google.generativeai as google_genai
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from langchain.chains import create_sql_query_chain
from langchain_community.utilities import SQLDatabase
from sqlalchemy import create_engine


load_dotenv()
db_host=os.getenv('PG_HOST')
db_user=os.getenv('PG_USER')
db_password=os.getenv('PG_PASSWORD')
db_database_name=os.getenv('PG_DATABASE')

# Create the SQLAlchemy Engine to connect to PostgreSQL
sql_engine = create_engine(f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}/{db_database_name}")

# Initialize database
db = SQLDatabase(sql_engine, sample_rows_in_table_info=3)
# Create SQL query chain
model = ChatOpenAI(model="gpt-3.5-turbo")
sql_query_chain = create_sql_query_chain(model, db)


def get_sql_result(question):
    # Get SQL from question (using model)
    sql = sql_query_chain.invoke({'question' : question})

    # Exceute the SQL
    result = db.run(sql)

    # Return the query and result
    return sql, result
    

st.set_page_config(page_title="I can fetch data using SQL")
st.header("Text to SQL Converter")
question = st.text_input("Enter question", key="input")
submit_btn = st.button("Ask")

if submit_btn:
    sql, result = get_sql_result(question)
    
    if sql and result is not None:
        st.write("Generated SQL")
        st.code(sql, language="sql")
        st.write("Query Result")
        st.write(result)


