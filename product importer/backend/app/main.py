
from fastapi import FastAPI, UploadFile, File, Depends
from fastapi.middleware.cors import CORSMiddleware
from .routers import upload, products, webhooks, bulk

app = FastAPI()

origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router)
app.include_router(products.router)
app.include_router(webhooks.router)
app.include_router(bulk.router)

@app.get("/")
def home():
    return {"message": "Product Importer Running"}
