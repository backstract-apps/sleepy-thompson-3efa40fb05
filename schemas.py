from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Lists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    list_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    list_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None


class ReadSubtasks(BaseModel):
    task_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    list_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    list_id: Optional[int]=None
    title: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubtasks(BaseModel):
    task_id: Optional[int]=None
    title: Optional[str]=None
    is_completed: Optional[int]=None

    class Config:
        from_attributes = True



class PutSubtasksId(BaseModel):
    id: int = Field(...)
    task_id: Optional[int]=None
    title: Optional[str]=None
    is_completed: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for get_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubtasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_subtasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
