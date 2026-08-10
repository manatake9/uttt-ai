from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "UTTT API is running"}