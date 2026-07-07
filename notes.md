lesson 0                USER
                  │
                  ▼
        Types URL in Browser
                  │
                  ▼
       Browser Creates Request
                  │
                  ▼
          Sends HTTP Request
                  │
                  ▼
            Flask Server
                  │
                  ▼
          Finds Matching Route
                  │
                  ▼
      Executes Python Function
                  │
                  ▼
     Function Returns Response
                  │
                  ▼
      Flask Creates HTTP Response
                  │
                  ▼
       Browser Receives Response
                  │
                  ▼
       Browser Renders Webpage
      
       LESSON 1 
   
   
## HTTP

HTTP is the language used between Browser(Client) and Server.

Browser creates HTTP Requests.

Server creates HTTP Responses.

Common Methods

GET → Ask for data

POST → Send data

Browser always starts the conversation.

INSTALLATION AND PIP
pip install flask

↓

pip contacts PyPI

↓

Downloads Flask

↓

Downloads Flask dependencies

↓

Stores everything inside

.venv/

↓

Lib/

↓

site-packages/

↓

Python can now import Flask


done creartinf insering selcting options 
                USER
                  │
                  ▼
          Types "Learn SQL"
                  │
                  ▼
             HTML FORM
                  │
        HTTP POST Request
                  │
                  ▼
            Flask (app.py)
                  │
                  ▼
      request.form.get("task")
                  │
                  ▼
        task = "Learn SQL"
                  │
                  ▼
     sqlite3.connect("taskflow.db")
                  │
                  ▼
               Cursor
                  │
                  ▼
 INSERT INTO tasks(title) VALUES(?)
                  │
                  ▼
             SQLite Database
                  │
             conn.commit()
                  │
                  ▼
         Data Saved Permanently
                  │
                  ▼
      SELECT * FROM tasks
                  │
                  ▼
         cursor.fetchall()
                  │
                  ▼
      Python List of Tuples
                  │
                  ▼
      render_template()
                  │
                  ▼
              Jinja2
                  │
                  ▼
                HTML
                  │
        HTTP Response
                  │
                  ▼
              Browser
                  │
                  ▼
         Updated Task List