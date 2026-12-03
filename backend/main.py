from fastapi import FastAPI,UploadFile, File
from fastapi.middleware.cors import CORSMiddleware



app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.get("/")
def home():
    return {"message":"Hello World"}


@app.post("/uploadfile")
async def upload_file(srt_file:UploadFile=File(...)):
    content=await srt_file.read()
    srt_text=content.decode("utf-8")
    print(srt_text)