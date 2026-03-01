from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "豆瓣电影API"}
@app.get("/top250")
def top250():
    return {"success": True, "movies": [{"title": "电影1", "rating": 9.0}]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
