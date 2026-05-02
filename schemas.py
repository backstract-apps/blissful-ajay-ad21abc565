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


class Projects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Skills(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    category: Optional[str]=None
    proficiency: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadSkills(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    category: Optional[str]=None
    proficiency: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Experiences(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company: Optional[str]=None
    role: Optional[str]=None
    start_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadExperiences(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company: Optional[str]=None
    role: Optional[str]=None
    start_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ContactMessages(BaseModel):
    sender_name: Optional[str]=None
    sender_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadContactMessages(BaseModel):
    sender_name: Optional[str]=None
    sender_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContactMessages(BaseModel):
    sender_name: Optional[str]=None
    sender_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    sender_name: Optional[str]=None
    sender_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExperiences(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company: Optional[str]=None
    role: Optional[str]=None
    start_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExperiencesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    company: Optional[str]=None
    role: Optional[str]=None
    start_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSkills(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    category: Optional[str]=None
    proficiency: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSkillsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    category: Optional[str]=None
    proficiency: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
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



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExperiencesIdQueryParams(BaseModel):
    """Query parameter validation for get_experiences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExperiencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_experiences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSkillsIdQueryParams(BaseModel):
    """Query parameter validation for get_skills_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSkillsIdQueryParams(BaseModel):
    """Query parameter validation for delete_skills_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
