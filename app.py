
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import os
import math
import heapq
import uvicorn

app = FastAPI()

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")


PLACES_DB = {

    "College": [
        {
            "id": "pesce_mandya",
            "name": "PES College of Engineering, Mandya",
            "lat": 12.5235,
            "lon": 76.8950,

            "departments": {

                "Data Science (3 Floors)": {

                    "rooms": [
                        "DS Entrance (Ground Floor)",
                        "HOD Room (Ground Floor)",
                        "Data Science Lab 1 (Ground Floor)",
                        "Data Science Lab 2 (Ground Floor)",
                        "Stairs / Lift (Ground Floor)",
                        "2nd Floor Lobby",
                        "Room 201 - Business Systems (2nd Floor)",
                        "Room 202 - Business Systems (2nd Floor)",
                        "Room 203 - Business Systems (2nd Floor)",
                        "3rd Floor Lobby",
                        "Classroom 301 - DS (3rd Floor)",
                        "Classroom 302 - DS (3rd Floor)",
                        "Seminar Hall - Left of 302 (3rd Floor)"
                    ],

                    "graph": {

                        "DS Entrance (Ground Floor)": {
                            "HOD Room (Ground Floor)": (
                                10, 0,
                                "Walk straight 10 steps on Ground Floor to reach HOD Room."
                            ),
                            "Data Science Lab 1 (Ground Floor)": (
                                15, 90,
                                "Turn right and walk 15 steps on Ground Floor to Data Science Lab 1."
                            ),
                            "Stairs / Lift (Ground Floor)": (
                                18, 270,
                                "Turn left and walk 18 steps to reach the Stairs and Lift."
                            )
                        },

                        "HOD Room (Ground Floor)": {
                            "DS Entrance (Ground Floor)": (
                                10, 180,
                                "Exit HOD Room and walk 10 steps back to DS Entrance."
                            ),
                            "Data Science Lab 1 (Ground Floor)": (
                                12, 90,
                                "Walk 12 steps right to Data Science Lab 1."
                            ),
                            "Stairs / Lift (Ground Floor)": (
                                15, 270,
                                "Walk 15 steps left to the Stairs and Lift."
                            )
                        },

                        "Data Science Lab 1 (Ground Floor)": {
                            "DS Entrance (Ground Floor)": (
                                15, 270,
                                "Exit Lab 1 and walk 15 steps to DS Entrance."
                            ),
                            "Data Science Lab 2 (Ground Floor)": (
                                10, 90,
                                "Continue straight 10 steps to Data Science Lab 2."
                            ),
                            "HOD Room (Ground Floor)": (
                                12, 270,
                                "Walk 12 steps left to HOD Room."
                            )
                        },

                        "Data Science Lab 2 (Ground Floor)": {
                            "Data Science Lab 1 (Ground Floor)": (
                                10, 270,
                                "Exit Lab 2 and walk 10 steps back to Lab 1."
                            )
                        },

                        "Stairs / Lift (Ground Floor)": {
                            "DS Entrance (Ground Floor)": (
                                18, 90,
                                "Walk 18 steps right to DS Entrance."
                            ),
                            "2nd Floor Lobby": (
                                20, 0,
                                "Take the stairs or lift up to the 2nd Floor Business Systems Lobby."
                            ),
                            "3rd Floor Lobby": (
                                30, 0,
                                "Take the stairs or lift up to the 3rd Floor Data Science Lobby."
                            )
                        },

                        "2nd Floor Lobby": {
                            "Stairs / Lift (Ground Floor)": (
                                20, 180,
                                "Take stairs or lift down to Ground Floor."
                            ),
                            "Room 201 - Business Systems (2nd Floor)": (
                                10, 90,
                                "Turn right on 2nd Floor and walk 10 steps to Room 201."
                            ),
                            "Room 202 - Business Systems (2nd Floor)": (
                                16, 90,
                                "Walk 16 steps down the 2nd Floor corridor to Room 202."
                            ),
                            "Room 203 - Business Systems (2nd Floor)": (
                                22, 90,
                                "Walk 22 steps down the 2nd Floor corridor to Room 203."
                            ),
                            "3rd Floor Lobby": (
                                15, 0,
                                "Take stairs up one floor to the 3rd Floor Lobby."
                            )
                        },

                        "Room 201 - Business Systems (2nd Floor)": {
                            "2nd Floor Lobby": (
                                10, 270,
                                "Exit Room 201 and walk 10 steps back to 2nd Floor Lobby."
                            )
                        },

                        "Room 202 - Business Systems (2nd Floor)": {
                            "2nd Floor Lobby": (
                                16, 270,
                                "Exit Room 202 and walk 16 steps back to 2nd Floor Lobby."
                            )
                        },

                        "Room 203 - Business Systems (2nd Floor)": {
                            "2nd Floor Lobby": (
                                22, 270,
                                "Exit Room 203 and walk 22 steps back to 2nd Floor Lobby."
                            )
                        },

                        "3rd Floor Lobby": {
                            "Stairs / Lift (Ground Floor)": (
                                30, 180,
                                "Take stairs or lift down to Ground Floor."
                            ),
                            "2nd Floor Lobby": (
                                15, 180,
                                "Take stairs down to 2nd Floor Lobby."
                            ),
                            "Classroom 301 - DS (3rd Floor)": (
                                12, 90,
                                "Turn right on 3rd Floor and walk 12 steps to Classroom 301."
                            ),
                            "Classroom 302 - DS (3rd Floor)": (
                                18, 90,
                                "Walk 18 steps along 3rd Floor corridor to Classroom 302."
                            )
                        },

                        "Classroom 301 - DS (3rd Floor)": {
                            "3rd Floor Lobby": (
                                12, 270,
                                "Exit 301 and walk 12 steps to 3rd Floor Lobby."
                            ),
                            "Classroom 302 - DS (3rd Floor)": (
                                8, 90,
                                "Walk straight 8 steps to Classroom 302."
                            )
                        },

                        "Classroom 302 - DS (3rd Floor)": {
                            "3rd Floor Lobby": (
                                18, 270,
                                "Exit 302 and walk 18 steps to 3rd Floor Lobby."
                            ),
                            "Classroom 301 - DS (3rd Floor)": (
                                8, 270,
                                "Walk 8 steps back to Classroom 301."
                            ),
                            "Seminar Hall - Left of 302 (3rd Floor)": (
                                8, 0,
                                "Turn left immediately outside Classroom 302 and walk 8 steps to the Seminar Hall."
                            )
                        },

                        "Seminar Hall - Left of 302 (3rd Floor)": {
                            "Classroom 302 - DS (3rd Floor)": (
                                8, 180,
                                "Exit Seminar Hall and turn right to reach Classroom 302."
                            )
                        }
                    }
                },

                "Computer Science (CSE)": {

                    "rooms": [
                        "CSE Entrance",
                        "AI & ML Lab",
                        "CSE HOD Cabin",
                        "Seminar Hall"
                    ],

                    "graph": {
                        "CSE Entrance": {
                            "AI & ML Lab": (
                                15, 90,
                                "Walk 15 steps right to AI & ML Lab."
                            )
                        },

                        "AI & ML Lab": {
                            "CSE Entrance": (
                                15, 270,
                                "Walk back to CSE Entrance."
                            ),
                            "CSE HOD Cabin": (
                                10, 0,
                                "Turn left to CSE HOD Cabin."
                            )
                        },

                        "CSE HOD Cabin": {
                            "AI & ML Lab": (
                                10, 180,
                                "Walk back to AI & ML Lab."
                            )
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

                    "rooms": [
                        "Main Gate",
                        "Computer Center",
                        "Central Library",
                        "Auditorium"
                    ],

                    "graph": {
                        "Main Gate": {
                            "Computer Center": (
                                20, 0,
                                "Walk straight 20 steps to Computer Center."
                            )
                        },

                        "Computer Center": {
                            "Main Gate": (
                                20, 180,
                                "Walk back to Main Gate."
                            ),
                            "Central Library": (
                                15, 90,
                                "Turn right to Central Library."
                            )
                        },

                        "Central Library": {
                            "Computer Center": (
                                15, 270,
                                "Walk back to Computer Center."
                            )
                        }
                    }
                }
            }
        },

        {
            "id": "mims_college",
            "name": "Mandya Institute of Medical Sciences (MIMS)",
            "lat": 12.5262,
            "lon": 76.9012,

            "departments": {
                "Academic Block": {

                    "rooms": [
                        "College Lobby",
                        "Anatomy Museum",
                        "Lecture Hall 1",
                        "Digital Library"
                    ],

                    "graph": {
                        "College Lobby": {
                            "Anatomy Museum": (
                                18, 90,
                                "Walk right 18 steps to Anatomy Museum."
                            )
                        },

                        "Anatomy Museum": {
                            "College Lobby": (
                                18, 270,
                                "Walk back to Lobby."
                            ),
                            "Lecture Hall 1": (
                                12, 0,
                                "Turn left to Lecture Hall 1."
                            )
                        },

                        "Lecture Hall 1": {
                            "Anatomy Museum": (
                                12, 180,
                                "Walk back to Anatomy Museum."
                            )
                        }
                    }
                }
            }
        },

        {
            "id": "bharathi_college",
            "name": "Bharathi College, Bharathinagara (Mandya)",
            "lat": 12.5830,
            "lon": 77.0540,

            "departments": {
                "Degree & PG Block": {

                    "rooms": [
                        "Main Entrance",
                        "Principal Office",
                        "Computer Lab",
                        "Reading Room"
                    ],

                    "graph": {
                        "Main Entrance": {
                            "Principal Office": (
                                14, 0,
                                "Walk straight 14 steps to Principal Office."
                            )
                        },

                        "Principal Office": {
                            "Main Entrance": (
                                14, 180,
                                "Walk back to Entrance."
                            ),
                            "Computer Lab": (
                                20, 90,
                                "Turn right to Computer Lab."
                            )
                        },

                        "Computer Lab": {
                            "Principal Office": (
                                20, 270,
                                "Walk back to Principal Office."
                            )
                        }
                    }
                }
            }
        }
    ],

    "Hospital": [

        {
            "id": "mims_hospital",
            "name": "MIMS District Hospital, Mandya",
            "lat": 12.5265,
            "lon": 76.9015,

            "departments": {
                "OPD & Emergency": {

                    "rooms": [
                        "Main Reception",
                        "General OPD",
                        "Pharmacy",
                        "X-Ray & Radiology",
                        "Emergency Ward"
                    ],

                    "graph": {
                        "Main Reception": {
                            "General OPD": (
                                15, 0,
                                "Walk straight 15 steps to General OPD."
                            ),
                            "Pharmacy": (
                                12, 90,
                                "Turn right and walk 12 steps to Pharmacy."
                            ),
                            "Emergency Ward": (
                                20, 270,
                                "Turn left and walk 20 steps to Emergency Ward."
                            )
                        },

                        "General OPD": {
                            "Main Reception": (
                                15, 180,
                                "Walk back to Main Reception."
                            ),
                            "X-Ray & Radiology": (
                                18, 90,
                                "Turn right to X-Ray & Radiology."
                            )
                        },

                        "Pharmacy": {
                            "Main Reception": (
                                12, 270,
                                "Walk back to Main Reception."
                            )
                        },

                        "X-Ray & Radiology": {
                            "General OPD": (
                                18, 270,
                                "Walk back to General OPD."
                            )
                        },

                        "Emergency Ward": {
                            "Main Reception": (
                                20, 90,
                                "Walk back to Main Reception."
                            )
                        }
                    }
                }
            }
        },

        {
            "id": "vikram_mandya",
            "name": "Vikram Hospital, Mandya",
            "lat": 12.5240,
            "lon": 76.8980,

            "departments": {
                "Diagnostics & Wards": {

                    "rooms": [
                        "Front Desk",
                        "Cardiology",
                        "Diagnostic Lab",
                        "ICU"
                    ],

                    "graph": {
                        "Front Desk": {
                            "Cardiology": (
                                14, 90,
                                "Turn right 14 steps to Cardiology."
                            )
                        },

                        "Cardiology": {
                            "Front Desk": (
                                14, 270,
                                "Walk back to Front Desk."
                            ),
                            "Diagnostic Lab": (
                                12, 0,
                                "Turn left to Diagnostic Lab."
                            )
                        },

                        "Diagnostic Lab": {
                            "Cardiology": (
                                12, 180,
                                "Walk back to Cardiology."
                            )
                        }
                    }
                }
            }
        }
    ],

    "Mall": [

        {
            "id": "mandya_central_mall",
            "name": "Mandya City Central Mall",
            "lat": 12.5225,
            "lon": 76.8975,

            "departments": {
                "Shopping & Food Court": {

                    "rooms": [
                        "Atrium Entrance",
                        "Fashion Store (Ground)",
                        "Electronics Zone (1st Floor)",
                        "Food Court (2nd Floor)",
                        "Gaming Zone"
                    ],

                    "graph": {
                        "Atrium Entrance": {
                            "Fashion Store (Ground)": (
                                15, 90,
                                "Turn right 15 steps to Fashion Store."
                            ),
                            "Electronics Zone (1st Floor)": (
                                22, 0,
                                "Take escalator up to 1st Floor Electronics Zone."
                            )
                        },

                        "Fashion Store (Ground)": {
                            "Atrium Entrance": (
                                15, 270,
                                "Walk back to Atrium Entrance."
                            )
                        },

                        "Electronics Zone (1st Floor)": {
                            "Atrium Entrance": (
                                22, 180,
                                "Take escalator down to Atrium."
                            ),
                            "Food Court (2nd Floor)": (
                                20, 0,
                                "Take escalator up to 2nd Floor Food Court."
                            )
                        },

                        "Food Court (2nd Floor)": {
                            "Electronics Zone (1st Floor)": (
                                20, 180,
                                "Go down to 1st Floor."
                            ),
                            "Gaming Zone": (
                                12, 90,
                                "Turn right 12 steps to Gaming Zone."
                            )
                        },

                        "Gaming Zone": {
                            "Food Court (2nd Floor)": (
                                12, 270,
                                "Walk back to Food Court."
                            )
                        }
                    }
                }
            }
        }
    ],

    "Theatre": [

        {
            "id": "sanjay_theatre",
            "name": "Sanjay Digital Theatre, Mandya",
            "lat": 12.5210,
            "lon": 76.8960,

            "departments": {
                "Screens & Lounges": {

                    "rooms": [
                        "Ticket Counter",
                        "Snack Bar",
                        "Screen 1 - Balcony",
                        "Screen 2 - Gold Class",
                        "Exit Gate"
                    ],

                    "graph": {
                        "Ticket Counter": {
                            "Snack Bar": (
                                12, 0,
                                "Walk straight 12 steps to Snack Bar."
                            ),
                            "Screen 1 - Balcony": (
                                18, 90,
                                "Turn right 18 steps to Screen 1 Balcony."
                            )
                        },

                        "Snack Bar": {
                            "Ticket Counter": (
                                12, 180,
                                "Walk back to Ticket Counter."
                            ),
                            "Screen 2 - Gold Class": (
                                15, 270,
                                "Turn left 15 steps to Screen 2 Gold Class."
                            )
                        },

                        "Screen 1 - Balcony": {
                            "Ticket Counter": (
                                18, 270,
                                "Walk back to Ticket Counter."
                            )
                        },

                        "Screen 2 - Gold Class": {
                            "Snack Bar": (
                                15, 90,
                                "Walk back to Snack Bar."
                            )
                        }
                    }
                }
            }
        },

        {
            "id": "nandini_theatre",
            "name": "Nandini Theatre, Mandya",
            "lat": 12.5205,
            "lon": 76.8945,

            "departments": {
                "Main Auditorium": {

                    "rooms": [
                        "Main Gate",
                        "Box Office",
                        "Balcony Entrance",
                        "Cafeteria"
                    ],

                    "graph": {
                        "Main Gate": {
                            "Box Office": (
                                10, 0,
                                "Walk straight 10 steps to Box Office."
                            )
                        },

                        "Box Office": {
                            "Main Gate": (
                                10, 180,
                                "Walk back to Main Gate."
                            ),
                            "Balcony Entrance": (
                                16, 90,
                                "Turn right 16 steps to Balcony Entrance."
                            )
                        },

                        "Balcony Entrance": {
                            "Box Office": (
                                16, 270,
                                "Walk back to Box Office."
                            )
                        }
                    }
                }
            }
        }
    ]
}


# ----------------------------------------
# DISTANCE CALCULATION
# ----------------------------------------

def haversine_distance(lat1, lon1, lat2, lon2):

    R = 6371.0

    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )

    distance = R * (
        2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    )

    return round(distance, 2)


# ----------------------------------------
# DIJKSTRA SHORTEST PATH ALGORITHM
# ----------------------------------------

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

                new_path = path + [{
                    "from": current,
                    "to": neighbor,
                    "steps": steps,
                    "bearing": bearing,
                    "instruction": instruction
                }]

                heapq.heappush(
                    queue,
                    (cost + steps, neighbor, new_path)
                )

    return None


# ----------------------------------------
# HOME PAGE
# ----------------------------------------

@app.get("/", response_class=HTMLResponse)
async def home():

    with open("templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())


# ----------------------------------------
# GET NEARBY PLACES
# ----------------------------------------

@app.get("/api/nearby")
async def get_nearby(
    category: str,
    lat: float = 12.5235,
    lon: float = 76.8950
):

    places = PLACES_DB.get(category, [])

    result = []

    for p in places:

        dist = haversine_distance(
            lat,
            lon,
            p["lat"],
            p["lon"]
        )

        result.append({
            "id": p["id"],
            "name": p["name"],
            "distance_km": dist,
            "departments": list(p["departments"].keys())
        })

    result.sort(key=lambda x: x["distance_km"])

    return {"places": result}


# ----------------------------------------
# GET ROOMS
# ----------------------------------------

@app.get("/api/rooms")
async def get_rooms(
    category: str,
    place_id: str,
    department: str
):

    for p in PLACES_DB.get(category, []):

        if p["id"] == place_id:

            rooms = p["departments"].get(
                department, {}
            ).get("rooms", [])

            return {"rooms": rooms}

    return {"rooms": []}


# ----------------------------------------
# INDOOR NAVIGATION
# ----------------------------------------

@app.get("/api/navigate")
async def navigate(
    category: str,
    place_id: str,
    department: str,
    start: str,
    end: str
):

    if start == end:
        return {
            "status": "arrived",
            "message": "You are already at this location."
        }

    for p in PLACES_DB.get(category, []):

        if p["id"] == place_id:

            graph = p["departments"].get(
                department, {}
            ).get("graph", {})

            path = find_shortest_path(
                graph,
                start,
                end
            )

            if path is not None:

                return {
                    "status": "success",
                    "waypoints": path
                }

            return {
                "status": "error",
                "message": "Path not mapped between these two points."
            }

    return {
        "status": "error",
        "message": "Place not found."
    }


# ----------------------------------------
# RUN SERVER
# ----------------------------------------

if __name__ == "__main__":

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )
