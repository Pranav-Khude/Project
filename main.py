
from fastapi import FastAPI 

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello from python!"}


def main():
    print("Hello from python!")


if __name__ == "__main__":
    main()
