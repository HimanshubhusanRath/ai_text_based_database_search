## Text to SQL
This project showcases the technique of using an LLM to accept plain text query (not SQL) from the user and then fetch the result from a SQL database. This consists of the below steps:
* Using an LLM to convert plain text to SQL.
* Executing this SQL in the database to get the result.

## Examples:
### 1. Using SQLite database
* Check <code> app_with_SQLite.py </code>
* In this example, the model is fed with the database schema (table, column information etc.) and a prompt with few query examples to help the model generate correct SQL.
* Run the app : ```streamlit run app_with_SQLite.py```

### 2. Using PostgreSQL database query chain
* Check <code> app_with_PostgreSQL_chain.py </code>
* In this example, SQLAlchemy engine and SQL query chain is used. So, the model is able to connect to the database and check the schema. NOTE: There's no need to feed schema information to the model.
* Run the app : ```streamlit run app_with_PostgreSQL_chain.py```

### 3. Using SQL-Agent
* Check <code> app_with_SQL_Agent.py</code>
* In this example, SQL agents and agent toolkits are used to perform the same operation.
* We can also see how the agent is working internally in a step by step manner (having verbose=True) while defining the SQL agent.
* Run the app : ```python app_with_SQL_Agent.py```

##### Note:
* For example-1, please run the sql.py to populate data in the SQLite database.
* For example-2 & 3, please run the ```database_setup_postgresql.sql``` file manually in PostgreSQL database. 
