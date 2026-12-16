
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import os
import math
import heapq
import uvicorn

app = FastAPI()

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")


def build_dept_graph(ground_left1, ground_left2, ground_right, top_right):
    rooms = [
        "Main Entrance",
        "Stairs (Ground Floor)",
        ground_left1,
        ground_left2,
        ground_right,
        "Stairs (First Floor)",
        "201 (Class Room)",
        "202 (Class Room)",
        "203 (Class Room)",
        "Stairs (Second Floor)",
        "301 (Class Room)",
        "302 (Class Room)",
        top_right
    ]

    graph = {
        "Main Entrance": {
            "Stairs (Ground Floor)": (
                10, 0,
                "Walk straight 10 steps from Main Entrance to Ground Floor Stairs."
            )
        },

        "Stairs (Ground Floor)": {
            "Main Entrance": (10, 180, "Walk 10 steps back to Main Entrance."),
            ground_left2: (12, 270, f"Turn left and walk 12 steps to {ground_left2}."),
            ground_left1: (20, 270, f"Turn left and walk 20 steps to {ground_left1}."),
            ground_right: (18, 90, f"Turn right and walk 18 steps to {ground_right}."),
            "Stairs (First Floor)": (20, 0, "Walk up the stairs to First Floor.")
        },

        ground_left2: {
            "Stairs (Ground Floor)": (12, 90, "Exit and walk 12 steps right to Stairs."),
            ground_left1: (8, 270, f"Walk 8 steps left to {ground_left1}.")
        },

        ground_left1: {
            ground_left2: (8, 90, f"Walk 8 steps right to {ground_left2}."),
            "Stairs (Ground Floor)": (20, 90, "Walk 20 steps right to Stairs.")
        },

        ground_right: {
            "Stairs (Ground Floor)": (18, 270, f"Exit {ground_right} and walk 18 steps left to Stairs.")
        },

        "Stairs (First Floor)": {
            "Stairs (Ground Floor)": (20, 180, "Walk down the stairs to Ground Floor."),
            "201 (Class Room)": (18, 270, "Turn left on First Floor and walk 18 steps to Room 201."),
            "202 (Class Room)": (14, 90, "Turn right on First Floor and walk 14 steps to Room 202."),
            "203 (Class Room)": (22, 90, "Turn right on First Floor and walk 22 steps to Room 203."),
            "Stairs (Second Floor)": (20, 0, "Walk up the stairs to Second Floor.")
        },

        "201 (Class Room)": {
            "Stairs (First Floor)": (18, 90, "Exit Room 201 and walk right to Stairs.")
        },

        "202 (Class Room)": {
            "Stairs (First Floor)": (14, 270, "Exit Room 202 and walk left to Stairs."),
            "203 (Class Room)": (8, 90, "Walk 8 steps right to Room 203.")
        },

        "203 (Class Room)": {
            "202 (Class Room)": (8, 270, "Walk 8 steps left to Room 202."),
            "Stairs (First Floor)": (22, 270, "Walk left to Stairs.")
        },

        "Stairs (Second Floor)": {
            "Stairs (First Floor)": (20, 180, "Walk down the stairs to First Floor."),
            "301 (Class Room)": (18, 270, "Turn left on Second Floor and walk 18 steps to Room 301."),
            "302 (Class Room)": (14, 90, "Turn right on Second Floor and walk 14 steps to Room 302."),
            top_right: (22, 90, f"Turn right and walk 22 steps past 302 to {top_right}.")
        },

        "301 (Class Room)": {
            "Stairs (Second Floor)": (18, 90, "Exit Room 301 and walk right to Stairs.")
        },

        "302 (Class Room)": {
            "Stairs (Second Floor)": (14, 270, "Exit Room 302 and walk left to Stairs."),
            top_right: (8, 90, f"Walk 8 steps right to {top_right}.")
        },

        top_right: {
            "302 (Class Room)": (8, 270, "Walk 8 steps left to Room 302."),
            "Stairs (Second Floor)": (22, 270, "Walk left to Stairs.")
        }
    }

    return {"rooms": rooms, "graph": graph}


# ==========================================
# PLACES DATABASE
# ==========================================

PLACES_DB = {

    "College": [

        {
            "id": "pesce_mandya",
            "name": "PES College of Engineering, Mandya",
            "lat": 12.5235,
            "lon": 76.8950,

            "departments": {

                "Data Science": build_dept_graph(
                    "BS HOD Room",
                    "DS HOD Room",
                    "DS Lab",
                    "Seminar Hall"
                ),

                "EEE Department": build_dept_graph(
                    "EEE HOD Room",
                    "EEE Lab",
                    "Project Room",
                    "Seminar Hall"
                ),

                "Civil Department": build_dept_graph(
                    "Civil HOD Room",
                    "Civil Lab",
                    "Survey Lab",
                    "CAD Lab"
                ),

                "CRC Department": build_dept_graph(
                    "CRC HOD Room",
                    "CRC Lab",
                    "Research Room",
                    "Seminar Hall"
                ),

                "GBL Department": build_dept_graph(
                    "Principle Room",
                    "Computer Lab",
                    "Placement Class Room",
                    "Library"
                )
            }
        },

        {
            "id": "mandya_univ",
            "name": "Mandya University, Mandya",
            "lat": 12.5218,
            "lon": 76.8951,

            "departments": {

                "Science Block": build_dept_graph(
                    "Admin Office",
                    "Physics Lab",
                    "Computer Center",
                    "Central Library"
                )
            }
        },

        {
            "id": "mims_college",
            "name": "Mandya Institute of Medical Sciences (MIMS)",
            "lat": 12.5262,
            "lon": 76.9012,

            "departments": {

                "Academic Block": build_dept_graph(
                    "Dean Office",
                    "Anatomy Lab",
                    "Lecture Hall",
                    "Digital Library"
                )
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
                        "X-Ray Lab",
                        "Emergency Ward"
                    ],

                    "graph": {

                        "Main Reception": {
                            "General OPD": (15, 0, "Walk straight 15 steps to General OPD."),
                            "Pharmacy": (12, 90, "Turn right to Pharmacy."),
                            "Emergency Ward": (20, 270, "Turn left to Emergency Ward.")
                        },

                        "General OPD": {
                            "Main Reception": (15, 180, "Walk back to Reception."),
                            "X-Ray Lab": (18, 90, "Turn right to X-Ray Lab.")
                        },

                        "Pharmacy": {
                            "Main Reception": (12, 270, "Walk back to Reception.")
                        },

                        "X-Ray Lab": {
                            "General OPD": (18, 270, "Walk back to General OPD.")
                        },

                        "Emergency Ward": {
                            "Main Reception": (20, 90, "Walk back to Reception.")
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
                        "Fashion Store",
                        "Electronics Zone",
                        "Food Court",
                        "Gaming Zone"
                    ],

                    "graph": {

                        "Atrium Entrance": {
                            "Fashion Store": (15, 90, "Turn right to Fashion Store."),
                            "Electronics Zone": (22, 0, "Go up to Electronics Zone.")
                        },

                        "Fashion Store": {
                            "Atrium Entrance": (15, 270, "Walk back to Atrium.")
                        },

                        "Electronics Zone": {
                            "Atrium Entrance": (22, 180, "Go down to Atrium."),
                            "Food Court": (20, 0, "Go up to Food Court.")
                        },

                        "Food Court": {
                            "Electronics Zone": (20, 180, "Go down to Electronics."),
                            "Gaming Zone": (12, 90, "Turn right to Gaming Zone.")
                        },

                        "Gaming Zone": {
                            "Food Court": (12, 270, "Walk back to Food Court.")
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
                        "Screen 1 Balcony",
                        "Screen 2 Gold"
                    ],

                    "graph": {

                        "Ticket Counter": {
                            "Snack Bar": (12, 0, "Walk straight to Snack Bar."),
                            "Screen 1 Balcony": (18, 90, "Turn right to Screen 1.")
                        },

                        "Snack Bar": {
                            "Ticket Counter": (12, 180, "Walk back to Ticket Counter."),
                            "Screen 2 Gold": (15, 270, "Turn left to Screen 2.")
                        },

                        "Screen 1 Balcony": {
                            "Ticket Counter": (18, 270, "Walk back to Ticket Counter.")
                        },

                        "Screen 2 Gold": {
                            "Snack Bar": (15, 90, "Walk back to Snack Bar.")
                        }
                    }
                }
            }
        }
    ]
}


# ==========================================
# HAVERSINE DISTANCE CALCULATION
# ==========================================

def haversine_distance(lat1, lon1, lat2, lon2):

    R = 6371.0

    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat / 2)**2
        +
        math.cos(math.radians(lat1))
        *
        math.cos(math.radians(lat2))
        *
        math.sin(dlon / 2)**2
    )

    return round(
        R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))),
        2
    )


# ==========================================
# DIJKSTRA SHORTEST PATH ALGORITHM
# ==========================================

def dijkstra_shortest_path(graph, start, end):

    if not graph or start not in graph or end not in graph:
        return None, 0

    distances = {
        node: float('inf')
        for node in graph
    }

    distances[start] = 0

    pq = [(0, start, [])]

    visited = set()

    while pq:

        current_dist, current_node, path = heapq.heappop(pq)

        if current_node in visited:
            continue

        visited.add(current_node)

        if current_node == end:
            return path, current_dist

        for neighbor, (steps, bearing, instruction) in graph.get(current_node, {}).items():

            if neighbor not in visited:

                new_dist = current_dist + steps

                if new_dist < distances.get(neighbor, float('inf')):

                    distances[neighbor] = new_dist

                    heapq.heappush(
                        pq,
                        (
                            new_dist,
                            neighbor,
                            path + [{
                                "from": current_node,
                                "to": neighbor,
                                "steps": steps,
                                "bearing": bearing,
                                "instruction": instruction
                            }]
                        )
                    )

    return None, 0


# ==========================================
# HOME PAGE
# ==========================================

@app.get("/", response_class=HTMLResponse)
async def home():

    try:

        with open("templates/index.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())

    except Exception as e:

        return HTMLResponse(
            content=f"Error loading index.html: {e}",
            status_code=500
        )


# ==========================================
# NEARBY PLACES API
# ==========================================

@app.get("/api/nearby")
async def get_nearby(
    category: str = "College",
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

    return JSONResponse(
        content={"places": result}
    )


# ==========================================
# ROOMS API
# ==========================================

@app.get("/api/rooms")
async def get_rooms(
    category: str = "College",
    place_id: str = "",
    department: str = ""
):

    for p in PLACES_DB.get(category, []):

        if p["id"] == place_id:

            return JSONResponse(
                content={
                    "rooms": p["departments"].get(department, {}).get("rooms", [])
                }
            )

    return JSONResponse(
        content={"rooms": []}
    )


# ==========================================
# NAVIGATION API
# ==========================================

@app.get("/api/navigate")
async def navigate(
    category: str = "College",
    place_id: str = "",
    department: str = "",
    start: str = "",
    end: str = ""
):

    if not start or not end:

        return JSONResponse(
            content={
                "status": "error",
                "message": "Please select both Start and Destination rooms."
            }
        )

    if start == end:

        return JSONResponse(
            content={
                "status": "arrived",
                "message": "You are already at this location."
            }
        )

    for p in PLACES_DB.get(category, []):

        if p["id"] == place_id:

            graph = p["departments"].get(department, {}).get("graph", {})

            path, total_steps = dijkstra_shortest_path(
                graph,
                start,
                end
            )

            if path:

                return JSONResponse(
                    content={

                        "status": "success",

                        "algorithm": "Dijkstra's Shortest Path",

                        "total_steps": total_steps,

                        "waypoints": path

                    }
                )

            return JSONResponse(
                content={
                    "status": "error",
                    "message": "No path found between selected rooms."
                }
            )

    return JSONResponse(
        content={
            "status": "error",
            "message": "Place not found."
        }
    )


# ==========================================
# RUN FASTAPI SERVER
# ==========================================

if __name__ == "__main__":

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )
