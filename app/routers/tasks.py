from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from .. import schemas
from ..auth import get_current_user
from ..database import get_db
from ..models import Task, User

router = APIRouter(prefix='/tasks', tags=['Tasks'])


@router.post('', response_model=schemas.TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    task_data: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = Task(**task_data.model_dump(), owner_id=current_user.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.get('', response_model=list[schemas.TaskOut])
def list_tasks(
    status_filter: str | None = Query(default=None, alias='status'),
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Task)

    if current_user.role != 'admin':
        query = query.filter(Task.owner_id == current_user.id)

    if status_filter:
        query = query.filter(Task.status == status_filter)

    return query.offset(skip).limit(limit).all()


@router.get('/{task_id}', response_model=schemas.TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task not found')

    if current_user.role != 'admin' and task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not allowed to access this task')

    return task


@router.put('/{task_id}', response_model=schemas.TaskOut)
def update_task(
    task_id: int,
    task_data: schemas.TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task not found')

    if current_user.role != 'admin' and task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not allowed to update this task')

    for field, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


@router.delete('/{task_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task not found')

    if current_user.role != 'admin' and task.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail='Not allowed to delete this task')

    db.delete(task)
    db.commit()
    return None
