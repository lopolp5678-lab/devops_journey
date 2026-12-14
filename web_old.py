from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse
import os
import sqlite3

app=FastAPI()

@app.get("/", response_class=HTMLResponse)
async def index():
    connection=sqlite3.connect('my_tasks.db')
    cursor=connection.cursor()
    cursor.execute('SELECT id, task FROM tasks')
    rows=cursor.fetchall()
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Home</title>
        <style>
            body { font-family: 'Courier New', monospace; background: #000; color: #00ff00; padding: 20px; }
            h1 { color: #00ff00; border-bottom: 1px solid #00ff00; padding-bottom: 10px; }
            h2 { color: #00ff00; }
            ul { list-style-type: none; padding: 0; }
            li { margin-bottom: 5px; font-size: 18px; }
        </style>
    </head>
    <body>
        <h1>Hi, this is my sait!</h1>
        <h2>Мои задачи:</h2>
        <ul> 
    """


    html+= "<h1>Мои задачи</h1>"
    for row in rows:
        html += f'<li>Задача №{row[0]}: {row[1]} <a href="/delete/{row[0]}" style="color: red; margin-left: 10px;">[Удалить]</a></li>'
    html += "</ul></body></html>"
    connection.close()
    return html
@app.get("/about", response_class=HTMLResponse)
async def about_me():
    html_content= """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Home</title>
    </head>
    <body>
        <h1>Эта страница обо мне</h1>
        <p>Меня зовут косатин и я хочу в DevOps</p>
    </body>
    </html>
    """
    return html_content

@app.get("/api/tasks")
async def get_tasks():
    connection=sqlite3.connect('my_tasks.db')
    cursor=connection.cursor()
    cursor.execute('SELECT id, task FROM tasks')
    rows=cursor.fetchall()
    for row in rows:
        print(row[0],row[1])
    return [{'id': row[0], 'task': row[1]} for row in rows]
    connection.close()


class Task(BaseModel):
    task: str

@app.post("/add_task")
async def add_tasks(item: Task):
    try:
        connection=sqlite3.connect('my_tasks.db')
        cursor=connection.cursor()
        cursor.execute('INSERT INTO tasks(task) VALUES (?)', (item.task,))
        connection.commit()
        connection.close()
        return {"status": "Задача добавлена", "task": item.task}
    except Exception as e:
        return {"error":str(e)}


@app.get("/delete/{task_id}")
async def delete_task(task_id: int):
    connection=sqlite3.connect('my_tasks.db')
    cursor=connection.cursor()
    cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    connection.commit()
    connection.close()
    return RedirectResponse(url="/", status_code=303)
