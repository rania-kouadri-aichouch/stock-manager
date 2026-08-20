from fastapi import FastAPI

from app.routers import auth, products

app = FastAPI(title="Stock Manager API")

app.include_router(auth.router)
app.include_router(products.router)


@app.get("/")
def read_root():
    return {"message": "Stock Manager API is running"}