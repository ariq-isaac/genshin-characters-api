from fastapi import FastAPI
from data import genshin_characters

app = FastAPI()

chara = genshin_characters.genshin_v2_0_characters

@app.get("/teyvat/")
async def get_character(nation: str | None = None):
    if nation is None:
        return chara
    
    return chara[nation]