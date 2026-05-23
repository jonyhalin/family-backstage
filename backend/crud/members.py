# -*- coding: utf-8 -*-
from sqlalchemy.orm import Session
from backend.models import FamilyMember

def get_members(db: Session):
    """
    获取所有家庭成员列表
    """
    return db.query(FamilyMember).all()

def get_member_by_token(db: Session, token: str):
    """
    通过免密登录 Token 获取家庭成员对象
    """
    return db.query(FamilyMember).filter(FamilyMember.mock_login_token == token).first()

def get_member_by_id(db: Session, member_id: int):
    """
    通过成员 ID 获取家庭成员对象
    """
    return db.query(FamilyMember).filter(FamilyMember.id == member_id).first()

