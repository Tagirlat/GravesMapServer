from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get(
    "/users",
    tags=["Пользователи"],
    summary="Получить пользователей")


async def get_user():
    return [{"id": 1, "name": "Artem"}]


command_list = ["Команда 1", "Команда 2", "Команда 3", "Команда 4", "Команда 5",]
@app.get("/", tags=["Функции"])
def main_menu():
    return command_list


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True, host="0.0.0.0", port=8000)