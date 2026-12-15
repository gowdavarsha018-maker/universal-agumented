from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import math
import heapq
import uvicorn

app = FastAPI()
import os

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

PLACES_DB = {
    "College": [
        {
            "id": "pesce_mandya",
            "name": "PES College of Engineering, Mandya",
            "lat": 12.5235,
            "lon": 76.8950,
            "departments": {
                "Data Science": {
                    "rooms": [
                        "DS Entrance",
                        "DS Main Corridor",
                        "Data Science Lab",
                        "DS HOD Cabin",
                        "Classroom 301"
                    ],
                    "graph": {
                        "DS Entrance": {
                            "DS Main Corridor": (20, 90, "Walk straight 20 steps into the Data Science Corridor.")
                        },
                        "DS Main Corridor": {
                            "DS Entrance": (20, 270, "Walk straight 20 steps back to DS Entrance."),
                            "Data Science Lab": (15, 180, "Turn right and walk 15 steps to reach Data Science Lab."),
                            "DS HOD Cabin": (10, 0, "Turn left and walk 10 steps to reach DS HOD Cabin."),
                            "Classroom 301": (25, 90, "Continue straight for 25 steps to reach Classroom 301.")
                        },
                        "Data Science Lab": {
                            "DS Main Corridor": (15, 0, "Exit lab and walk 15 steps back to DS Main Corridor.")
                        },
                        "DS HOD Cabin": {
                            "DS Main Corridor": (10, 180, "Exit cabin and walk 10 steps back to DS Main Corridor.")
                        },
                        "Classroom 301": {
                            "DS Main Corridor": (25, 270, "Exit classroom and walk 25 steps back to DS Main Corridor.")
                        }
                    }
                },
                "Computer Science & Engineering (CSE)": {
                    "rooms": [
                        "CSE Entrance",
                        "CSE Corridor",
                        "AI & ML Lab",
                        "Project Lab",
                        "CSE Seminar Hall"
                    ],
                    "graph": {
                        "CSE Entrance": {
                            "CSE Corridor": (18, 90, "Walk straight 18 steps into the CSE Corridor.")
                        },
                        "CSE Corridor": {
                            "CSE Entrance": (18, 270, "Walk back to CSE Entrance."),
                            "AI & ML Lab": (12, 0, "Turn left and walk 12 steps to AI & ML Lab."),
                            "Project Lab": (20, 180, "Turn right and walk 20 steps to Project Lab."),
                            "CSE Seminar Hall": (30, 90, "Walk straight 30 steps to CSE Seminar Hall.")
                        },
                        "AI & ML Lab": {
                            "CSE Corridor": (12, 180, "Exit lab and return to CSE Corridor.")
                        },
                        "Project Lab": {
                            "CSE Corridor": (20, 0, "Exit lab and return to CSE Corridor.")
                        },
                        "CSE Seminar Hall": {
                            "CSE Corridor": (30, 270, "Exit hall and return to CSE Corridor.")
                        }
                    }
                },
                "Electronics & Communication (ECE)": {
                    "rooms": [
                        "ECE Entrance",
                        "ECE Lobby",
                        "VLSI Design Lab",
                        "Embedded Systems Lab",
                        "ECE HOD Room"
                    ],
                    "graph": {
                        "ECE Entrance": {
                            "ECE Lobby": (15, 0, "Walk straight 15 steps into ECE Lobby.")
                        },
                        "ECE Lobby": {
                            "ECE Entrance": (15, 180, "Walk back to ECE Entrance."),
                            "VLSI Design Lab": (22, 90, "Turn right and walk 22 steps to VLSI Design Lab."),
                            "Embedded Systems Lab": (18, 270, "Turn left and walk 18 steps to Embedded Systems Lab."),
                            "ECE HOD Room": (10, 0, "Continue straight 10 steps to ECE HOD Room.")
                        },
                        "VLSI Design Lab": {
                            "ECE Lobby": (22, 270, "Exit lab and walk back to ECE Lobby.")
                        },
                        "Embedded Systems Lab": {
                            "ECE Lobby": (18, 90, "Exit lab and walk back to ECE Lobby.")
                        },
                        "ECE HOD Room": {
                            "ECE Lobby": (10, 180, "Exit room and return to ECE Lobby.")
                        }
                    }
                },
                "Mechanical Engineering": {
                    "rooms": [
                        "Mech Block Gate",
                        "Workshop Corridor",
                        "CAD/CAM Lab",
                        "Thermal Engineering Lab",
                        "Mech Staff Room"
                    ],
                    "graph": {
                        "Mech Block Gate": {
                            "Workshop Corridor": (25, 180, "Walk straight 25 steps into Workshop Corridor.")
                        },
                        "Workshop Corridor": {
                            "Mech Block Gate": (25, 0, "Walk back to Mech Block Gate."),
                            "CAD/CAM Lab": (15, 90, "Turn left and walk 15 steps to CAD/CAM Lab."),
                            "Thermal Engineering Lab": (20, 270, "Turn right and walk 20 steps to Thermal Engineering Lab."),
                            "Mech Staff Room": (12, 180, "Walk straight 12 steps to Mech Staff Room.")
                        },
                        "CAD/CAM Lab": {
                            "Workshop Corridor": (15, 270, "Exit lab and return to Workshop Corridor.")
                        },
                        "Thermal Engineering Lab": {
                            "Workshop Corridor": (20, 90, "Exit lab and return to Workshop Corridor.")
                        },
                        "Mech Staff Room": {
                            "Workshop Corridor": (12, 0, "Exit staff room and return to Workshop Corridor.")
                        }
                    }
                },
                "Civil Engineering": {
                    "rooms": [
                        "Civil Entrance",
                        "Survey Lab",
                        "Concrete Testing Lab",
                        "Civil Drawing Hall"
                    ],
                    "graph": {
                        "Civil Entrance": {
                            "Survey Lab": (15, 90, "Walk straight 15 steps to Survey Lab.")
                        },
                        "Survey Lab": {
                            "Civil Entrance": (15, 270, "Walk back to Civil Entrance."),
                            "Concrete Testing Lab": (20, 90, "Continue straight 20 steps to Concrete Testing Lab."),
                            "Civil Drawing Hall": (14, 0, "Turn left and walk 14 steps to Civil Drawing Hall.")
                        },
                        "Concrete Testing Lab": {
                            "Survey Lab": (20, 270, "Walk back to Survey Lab.")
                        },
                        "Civil Drawing Hall": {
                            "Survey Lab": (14, 180, "Walk back to Survey Lab.")
                        }
                    }
                }
            }
        },
        {
            "id": "mandya_univ",
            "name": "Mandya University, Mandya",
            "lat": 12.5218,
            "lon": 76.8951,
            "departments": {
                "Science & Computer Block": {
                    "rooms": ["Main Gate", "Physics Lab", "Computer Center", "Central Library"],
                    "graph": {
                        "Main Gate": {"Physics Lab": (20, 0, "Walk straight 20 steps to Physics Lab.")},
                        "Physics Lab": {
                            "Main Gate": (20, 180, "Walk back to Main Gate."),
                            "Computer Center": (15, 90, "Turn right to Computer Center."),
                            "Central Library": (25, 0, "Walk straight to Central Library.")
                        },
                        "Computer Center": {"Physics Lab": (15, 270, "Walk back to Physics Lab.")},
                        "Central Library": {"Physics Lab": (25, 180, "Walk back to Physics Lab.")}
                    }
                }
            }
        }
    ]
}

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    return round(R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))), 2)

def find_shortest_path(graph, start, end):
    if start not in graph or end not in graph:
        return None
    queue = [(0, start, [])]
    visited = set()
    while queue:
        cost, current, path = heapq.heappop(queue)
        if current in visited:
            continue
        visited.add(current)
        if current == end:
            return path
        for neighbor, (steps, bearing, instruction) in graph[current].items():
            if neighbor not in visited:
                heapq.heappush(queue, (cost + steps, neighbor, path + [{
                    "from": current,
                    "to": neighbor,
                    "steps": steps,
                    "bearing": bearing,
                    "instruction": instruction
                }]))
    return None

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/nearby")
async def get_nearby(category: str, lat: float = 12.5235, lon: float = 76.8950):
    places = PLACES_DB.get(category, [])
    result = []
    for p in places:
        dist = haversine_distance(lat, lon, p["lat"], p["lon"])
        result.append({
            "id": p["id"],
            "name": p["name"],
            "distance_km": dist,
            "departments": list(p["departments"].keys())
        })
    result.sort(key=lambda x: x["distance_km"])
    return {"places": result}

@app.get("/api/rooms")
async def get_rooms(category: str, place_id: str, department: str):
    for p in PLACES_DB.get(category, []):
        if p["id"] == place_id:
            return {"rooms": p["departments"].get(department, {}).get("rooms", [])}
    return {"rooms": []}

@app.get("/api/navigate")
async def navigate(category: str, place_id: str, department: str, start: str, end: str):
    if start == end:
        return {"status": "arrived", "message": "You are already at this location."}
    for p in PLACES_DB.get(category, []):
        if p["id"] == place_id:
            graph = p["departments"].get(department, {}).get("graph", {})
            path = find_shortest_path(graph, start, end)
            if path:
                return {"status": "success", "waypoints": path}
    return {"status": "error", "message": "Path not found."}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8003, reload=False)
