from fastapi import FastAPI, HTTPException
from data import genshin_characters

app = FastAPI()

chara = genshin_characters.genshin_v2_0_characters

VALID_NATIONS = ['inazuma', 'mondstadt', 'liyue', 'snezhnaya', 'outlander']

@app.get("/teyvat/")
async def get_character(nation: str | None = None):
    if nation is None:
        return chara

    if nation.lower() not in VALID_NATIONS:
        raise HTTPException(
            status_code=404,
            detail=f"Error: nation {nation} is not found."
        )
    
    return chara[nation]