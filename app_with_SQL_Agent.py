from langchain.agents import create_sql_agent
from langchain.agents.agent_toolkits import SQLDatabaseToolkit
from langchain.sql_database import SQLDatabase
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Setup database and model
load_dotenv()
db_host=os.getenv('PG_HOST')
db_user=os.getenv('PG_USER')
db_password=os.getenv('PG_PASSWORD')
db_database_name=os.getenv('PG_DATABASE')

# Database connection
db = SQLDatabase.from_uri(f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}/{db_database_name}")
llm = ChatOpenAI(model="gpt-4", temperature=0)
toolkit = SQLDatabaseToolkit(llm=llm, db=db)

# Create the agent
agent = create_sql_agent(llm=llm, toolkit=toolkit, verbose=True) # Verbose=True will print all the internal activities by the agent.

# Ask Question
while True:
    ques = input("Enter the question") # Can ask questions like total number of students, averge of marks in each subject etc. (Check the database_setup file to see the data)
    if ques.strip()=='end':
        break
    res = agent.invoke(ques)
    print(res)
    