from pydantic import BaseModel, Field
from fastapi import FastAPI, Path, Query, HTTPException, Depends  # 2. 导入Depends
from fastapi.responses import HTMLResponse, FileResponse

app = FastAPI()

# @app.middleware("http")
# async def middleware1(request, call_next):
#     print("中间件1 start")
#     response = await call_next(request)
#     print("中间件1 end")
#     return response


# @app.middleware("http")
# async def middleware2(request, call_next):
#     print("中间件2 start")
#     response = await call_next(request)
#     print("中间件2 end")
#     return response

@app.get("/")
async def root():
    return {"message": "Hello World"}

# 装饰器
# 实例app，请求方法，请求路径
# @app.get("/hello")
# async def say_hello():
#     return {"message": "你好 FastAPI"}

# @app.get("/user/hello")
# async def say_message():
#     return {"message": "我正在学习FastAPI..."}


# 路径参数
# @app.get("/book/{id}")
# async def get_book(id: int):
#     return {"id": id, "title": f"这是第{id}本书"}

# @app.get("/user/id/{id}")
# async def get_userid(id: int = Path(..., gt=0, lt=101, description="用户id，取值范围1-100")):
#     return {"id": id, "title": f"普通用户 {id}"}

# @app.get("/author/{name}")
# async def get_name(name: str = Path(..., min_length=2, max_length=10)):
#     return {"name": f"这是{name}的信息"}

# 需求 查询新闻 -> 分页, skip: 跳过的记录数,  limit: 返回的记录数 10
# @app.get("/news/news_list")
# async def get_news_list(
#     skip: int = Query(0, description="跳过的记录数", lt=100),
#     limit: int = Query(10, description="返回的记录数")
# ):
#     return {"skip": skip, "limit": limit}

# 注册：用户名和密码 -> str
# class User(BaseModel):
#     username: str = Field(default="Misty", min_length=2, max_length=10, description="用户名，长度要求2-10个字")
#     password: str = Field(min_length=3, max_length=20)

# @app.post("/register")
# async def register(user: User):
#     return user

# @app.get("/html", response_class=HTMLResponse)
# async def get_html():
#     return "<h1>Hello World</h1>"

# 接口: 返回一张图片内容
# @app.get("/file")
# async def get_file():
#     path = "./files/1.jpg"
#     return FileResponse(path)

# 需求：新闻接口 -> 响应数据格式 id、title、content
# class News(BaseModel):
#     id: int
#     title: str
#     content: str

# @app.get("/news/{id}", response_model=News)
# async def get_news(id: int,):
#     return {
#         "id": id,
#         "title": f"这是第{id}本书",
#         "content": "这是一本好书"
#     }

# 需求：按 id 查询新闻 -> 1 - 6
# @app.get("/news/{id}")
# async def get_news(id: int):
#     id_list = [1, 2, 3, 4, 5, 6]
#     if id not in id_list:
#         raise HTTPException(status_code=404, detail="您查找的新闻不存在")
#     return {"id": id}

# 分页参数逻辑共用：新闻列表和用户列表
# 1. 依赖项
async def common_parameters(
        skip: int = Query(0, ge=0),
        limit: int = Query(10, le=60)
):
    return {"skip": skip, "limit": limit}

# 3. 声明依赖项 -> 依赖注入
@app.get("/news/news_list")
async def get_news_list(commons=Depends(common_parameters)):
    return commons

@app.get("/user/user_list")
async def get_user_list(commons=Depends(common_parameters)):
    return commons