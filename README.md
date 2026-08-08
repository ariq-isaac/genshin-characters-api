# Genshin Characters API - MVP

## NOTE:
This is just the Minimum Viable Project. And all characters are based on version 2.0.
## Overview

A lightweight FastAPI-based REST API that provides information about Genshin Impact characters organized by their regional origins from version 2.0 of the game.

## Features

- **Region-based filtering**: Query characters by their nation of origin in Teyvat
- **Character metadata**: Access character details including rarity, element, weapon type, and debut version
- **Simple REST interface**: Easy-to-use HTTP endpoints for character data retrieval

## Endpoints

### GET `/teyvat/`

Retrieves character data from the Genshin Impact universe.

**Query Parameters:**
- `nation` (optional): Filter characters by region. Supported values:
  - `inazuma` - Characters from Inazuma
  - `mondstadt` - Characters from Mondstadt
  - `liyue` - Characters from Liyue
  - `snezhnaya` - Characters from Snezhnaya
  - `outlander` - Non-regional characters (e.g., Traveler)

**Responses:**

- **Without `nation` parameter**: Returns all characters organized by nation
  ```json
  {
    "inazuma": [...],
    "mondstadt": [...],
    "liyue": [...],
    "snezhnaya": [...],
    "outlander": [...]
  }
  ```

- **With `nation` parameter**: Returns characters from the specified nation
  ```json
  [
    {
      "name": "Kamisato Ayaka",
      "rarity": 5,
      "element": "Cryo",
      "weapon": "Sword",
      "debut_version": "2.0"
    },
    ...
  ]
  ```

## Character Data Structure

Each character object contains:

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Character name |
| `rarity` | integer | Character rarity (4 or 5 stars) |
| `element` | string or array | Element type(s) (e.g., "Cryo", "Pyro") |
| `weapon` | string | Weapon type used by character |
| `debut_version` | string | Game version when character was released |

## Supported Regions

- **Inazuma** - 4 characters
- **Mondstadt** - 18 characters
- **Liyue** - 13 characters
- **Snezhnaya** - 1 character
- **Outlander** - 1 character (Traveler)

## Running the API

```bash
# Install dependencies
pip install fastapi uvicorn

# Start the development server
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

Interactive API documentation: `http://localhost:8000/docs`

## Example Usage

```bash
# Get all characters
curl http://localhost:8000/teyvat/

# Get Mondstadt characters only
curl http://localhost:8000/teyvat/?nation=mondstadt

# Get Liyue characters only
curl http://localhost:8000/teyvat/?nation=liyue
```

## Project Structure

```
genshin-characters/
├── main.py                      # FastAPI application entry point
├── data/
│   ├── __init__.py
│   └── genshin_characters.py   # Character data source
└── README.md                    # This file
```

## Tech Stack

- **Framework**: FastAPI
- **Server**: Uvicorn
- **Python Version**: 3.10+

## Future Enhancements

- Add character filtering by element or weapon type
- Implement pagination for large result sets
- Add additional character metadata (constellation, talents, etc.)
- Support for multiple game versions
- Database integration for scalability
- Authentication and rate limiting
