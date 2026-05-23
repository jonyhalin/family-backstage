# -*- coding: utf-8 -*-
import os
from fastapi import FastAPI, Depends, HTTPException, Header, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from backend.core import get_db
from backend.models import FamilyMember
from backend.routers import members, tasks, evidence
from backend.crud import members as crud_members

app = FastAPI(
    title="家庭后台 API",
    description="黑客松 MVP 接口服务，包含 LLM 对话提取与简易待办流转",
    version="1.0.0"
)

# 允许前端 React 跨域联调
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 黑客松期间允许所有来源，方便队友本地前端直接请求
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载本地静态文件托管目录，用于前端渲染完成证据图
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
os.makedirs(STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# 注册 API 路由
app.include_router(members.router)
app.include_router(tasks.router)
app.include_router(evidence.router)


def get_current_member(
    x_token: str = Header(None, alias="x-token", description="MVP免密登录Token，如 token_tangning"),
    db: Session = Depends(get_db)
) -> FamilyMember:
    """
    极简的免密登录鉴权依赖项。
    前端在 Request Header 中传入 'x-token: token_tangning'。
    后端拦截并查询数据库中对应的家庭成员。
    """
    if not x_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="请求未携带有效的 x-token Header，无法识别当前家庭成员"
        )
    
    # 调用 crud 模块解耦直接查库动作
    member = crud_members.get_member_by_token(db, x_token)
    if not member:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无效的登录 Token，未找到匹配的家庭成员"
        )
    return member


@app.get("/", tags=["系统"])
def read_root():
    """
    服务健康检查接口
    """
    return {
        "status": "healthy",
        "message": "欢迎使用家庭后台 API 服务！",
        "docs_url": "/docs"
    }


@app.get("/api/members/me", tags=["家庭成员"])
def get_my_info(current_member: FamilyMember = Depends(get_current_member)):
    """
    获取当前登录人信息 (用于身份切换后的前端展示)
    """
    return {
        "id": current_member.id,
        "display_name": current_member.display_name,
        "role": current_member.role,
        "relationship": current_member.relationship
    }
