from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

# 装饰器
# 实例app，请求方法，请求路径
@app.get("/hello")
async def say_hello():
    return {"message": "你好 FastAPI"}

@app.get("/user/hello")
async def say_message():
    return {"message": "我正在学习FastAPI..."}


# 路径参数
@app.get("/book/{id}")
async def get_book(id: int):
    return {"id": id, "title": f"这是第{id}本书"}

@app.get("/user/id/{id}")
async def get_userid(id: int):
    return {"id": id, "title": f"普通用户 {id}"}
