
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from fastapi import FastAPI, Request

app = FastAPI()

engine = create_engine('sqlite:///database.db')
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key = True)
    name = Column(String)
    state = Column(Integer, default=0)


Base.metadata.create_all(engine)


@app.post('/create_task')
async def create_task(request : Request):
    data = await request.json()
    task_name = data['name']
    # add task to database
    session.add(Task(name = task_name))
    session.commit()
    return {'msg': 'task created'}


@app.get('/tasks')
def show_tasks():
    return {'tasks': session.query(Task).all()}


@app.post('/update_task')
async def create_task(request : Request):
    data = await request.json()
    task_id = data['task_id']
    task_state = data['state']
    task = session.query(Task).filter_by(id = task_id).one()
    task.state = task_state
    session.commit()
    return {'msg': 'task updated'}


@app.post('/delete_task')
async def delete_task(request : Request):
    data = await request.json()
    task_id = data['task_id']
    task = session.query(Task).filter_by(id = task_id)
    task.delete()
    session.commit()
    return {'msg': 'task deleted'}
