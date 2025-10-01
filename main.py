from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/count")
async def check_number(value: int) -> dict[str, str]:
    """クエリパラメータ value を受け取って奇数/偶数を判定"""
    if value % 2 == 0:
        result = "偶数です"
    else:
        result = "奇数です"
    return {"number": str(value), "result": result} 


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
