from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_projects(request: Request, db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_projects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(
    request: Request,
    db: Session,
    raw_data: schemas.PostProjects,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    description: str = raw_data.description
    category: str = raw_data.category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "category": category,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_projects_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProjectsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    description: str = raw_data.description
    category: str = raw_data.category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "category": category,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()

        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def delete_projects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_contact_messages(request: Request, db: Session):

    query = db.query(models.ContactMessages)

    contact_messages_all = query.all()
    contact_messages_all = (
        [new_data.to_dict() for new_data in contact_messages_all]
        if contact_messages_all
        else contact_messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_all": contact_messages_all},
    }
    return res


async def get_contact_messages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ContactMessages)
    query = query.filter(and_(models.ContactMessages.id == id))

    contact_messages_one = query.first()

    contact_messages_one = (
        (
            contact_messages_one.to_dict()
            if hasattr(contact_messages_one, "to_dict")
            else vars(contact_messages_one)
        )
        if contact_messages_one
        else contact_messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_one": contact_messages_one},
    }
    return res


async def post_contact_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostContactMessages,
):
    sender_name: str = raw_data.sender_name
    sender_email: str = raw_data.sender_email
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "message": message,
        "sender_name": sender_name,
        "sender_email": sender_email,
        "created_at_dt": created_at_dt,
    }
    new_contact_messages = models.ContactMessages(**record_to_be_added)
    db.add(new_contact_messages)
    db.commit()
    db.refresh(new_contact_messages)
    contact_messages_inserted_record = new_contact_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_inserted_record": contact_messages_inserted_record},
    }
    return res


async def put_contact_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutContactMessagesId,
):
    id: Union[int, float] = raw_data.id
    sender_name: str = raw_data.sender_name
    sender_email: str = raw_data.sender_email
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ContactMessages)
    query = query.filter(and_(models.ContactMessages.id == id))
    contact_messages_edited_record = query.first()

    if contact_messages_edited_record:
        for key, value in {
            "id": id,
            "message": message,
            "sender_name": sender_name,
            "sender_email": sender_email,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(contact_messages_edited_record, key, value)

        db.commit()

        db.refresh(contact_messages_edited_record)

        contact_messages_edited_record = (
            contact_messages_edited_record.to_dict()
            if hasattr(contact_messages_edited_record, "to_dict")
            else vars(contact_messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_edited_record": contact_messages_edited_record},
    }
    return res


async def delete_contact_messages_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ContactMessages)
    query = query.filter(and_(models.ContactMessages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contact_messages_deleted = record_to_delete.to_dict()
    else:
        contact_messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_deleted": contact_messages_deleted},
    }
    return res


async def get_experiences(request: Request, db: Session):

    query = db.query(models.Experiences)

    experiences_all = query.all()
    experiences_all = (
        [new_data.to_dict() for new_data in experiences_all]
        if experiences_all
        else experiences_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"experiences_all": experiences_all},
    }
    return res


async def get_experiences_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Experiences)
    query = query.filter(and_(models.Experiences.id == id))

    experiences_one = query.first()

    experiences_one = (
        (
            experiences_one.to_dict()
            if hasattr(experiences_one, "to_dict")
            else vars(experiences_one)
        )
        if experiences_one
        else experiences_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"experiences_one": experiences_one},
    }
    return res


async def post_experiences(
    request: Request,
    db: Session,
    raw_data: schemas.PostExperiences,
):
    user_id: Union[int, float] = raw_data.user_id
    company: str = raw_data.company
    role: str = raw_data.role
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "company": company,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_experiences = models.Experiences(**record_to_be_added)
    db.add(new_experiences)
    db.commit()
    db.refresh(new_experiences)
    experiences_inserted_record = new_experiences.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"experiences_inserted_record": experiences_inserted_record},
    }
    return res


async def put_experiences_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutExperiencesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    company: str = raw_data.company
    role: str = raw_data.role
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Experiences)
    query = query.filter(and_(models.Experiences.id == id))
    experiences_edited_record = query.first()

    if experiences_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "company": company,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(experiences_edited_record, key, value)

        db.commit()

        db.refresh(experiences_edited_record)

        experiences_edited_record = (
            experiences_edited_record.to_dict()
            if hasattr(experiences_edited_record, "to_dict")
            else vars(experiences_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"experiences_edited_record": experiences_edited_record},
    }
    return res


async def delete_experiences_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Experiences)
    query = query.filter(and_(models.Experiences.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        experiences_deleted = record_to_delete.to_dict()
    else:
        experiences_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"experiences_deleted": experiences_deleted},
    }
    return res


async def get_skills(request: Request, db: Session):

    query = db.query(models.Skills)

    skills_all = query.all()
    skills_all = (
        [new_data.to_dict() for new_data in skills_all] if skills_all else skills_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skills_all": skills_all},
    }
    return res


async def get_skills_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Skills)
    query = query.filter(and_(models.Skills.id == id))

    skills_one = query.first()

    skills_one = (
        (skills_one.to_dict() if hasattr(skills_one, "to_dict") else vars(skills_one))
        if skills_one
        else skills_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skills_one": skills_one},
    }
    return res


async def post_skills(
    request: Request,
    db: Session,
    raw_data: schemas.PostSkills,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    category: str = raw_data.category
    proficiency: Union[int, float] = raw_data.proficiency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "category": category,
        "proficiency": proficiency,
        "created_at_dt": created_at_dt,
    }
    new_skills = models.Skills(**record_to_be_added)
    db.add(new_skills)
    db.commit()
    db.refresh(new_skills)
    skills_inserted_record = new_skills.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skills_inserted_record": skills_inserted_record},
    }
    return res


async def put_skills_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSkillsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    category: str = raw_data.category
    proficiency: Union[int, float] = raw_data.proficiency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Skills)
    query = query.filter(and_(models.Skills.id == id))
    skills_edited_record = query.first()

    if skills_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "category": category,
            "proficiency": proficiency,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(skills_edited_record, key, value)

        db.commit()

        db.refresh(skills_edited_record)

        skills_edited_record = (
            skills_edited_record.to_dict()
            if hasattr(skills_edited_record, "to_dict")
            else vars(skills_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skills_edited_record": skills_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_skills_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Skills)
    query = query.filter(and_(models.Skills.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        skills_deleted = record_to_delete.to_dict()
    else:
        skills_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skills_deleted": skills_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzdW1vbmhvc3NhaW4zMDBAb3V0bG9vay5jb20iLCAidXNlcl9pZCI6ICI1ZmExZGI3MjljZmE0YWE4OWE4N2MwMzY5ODUyMWU4ZiIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTE0IiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICI1ZmExZGI3MjljZmE0YWE4OWE4N2MwMzY5ODUyMWU4ZiIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3ODI5NzI1MywgImV4cGlyeV90aW1lIjogMTc3ODI5NzI1M32_fsTN8zaBeXVMeO8L99Mt0Au1lDX6_D4-ylSLBh7NaSYntAD02-2By0mZv7JRM44QyIa-xY5CA7OS9AHw5vUK",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_8a199a7fa57f414991973dac8371bc0f",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """XmJ_UPZ89uLrJ3TUWfIidf13zIdiRrhe-8xklv6okXA="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """XmJ_UPZ89uLrJ3TUWfIidf13zIdiRrhe-8xklv6okXA="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """XmJ_UPZ89uLrJ3TUWfIidf13zIdiRrhe-8xklv6okXA=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
