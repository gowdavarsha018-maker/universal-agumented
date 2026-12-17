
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


# =========================================================
# COLLEGE CAMPUS DATA
# =========================================================

CAMPUS_ROOMS = [
    "Main Entrance",
    "GBL Department",
    "IS Department",
    "CRC Department",
    "EEE Department",
    "DS Department",
    "Civil Department",
    "Admin Block"
]

CAMPUS_GRAPH = {
    "Main Entrance": {
        "GBL Department": (
            15, 0,
            "Walk straight 15 steps from Main Entrance to GBL Department."
        )
    },

    "GBL Department": {
        "Main Entrance": (15, 180, "Walk 15 steps back to Main Entrance."),
        "IS Department": (25, 270, "Turn left and walk 25 steps to IS Department."),
        "CRC Department": (25, 90, "Turn right and walk 25 steps to CRC Department."),
        "Admin Block": (35, 0, "Walk straight 35 steps past the fountain to Admin Block.")
    },

    "IS Department": {
        "GBL Department": (25, 90, "Walk 25 steps back toward GBL Department."),
        "EEE Department": (25, 0, "Walk straight 25 steps north to EEE Department.")
    },

    "EEE Department": {
        "IS Department": (25, 180, "Walk 25 steps south to IS Department."),
        "DS Department": (20, 90, "Walk 20 steps east to DS Department.")
    },

    "DS Department": {
        "EEE Department": (20, 270, "Walk 20 steps west to EEE Department."),
        "Admin Block": (20, 90, "Walk 20 steps east to Admin Block.")
    },

    "Admin Block": {
        "DS Department": (20, 270, "Walk 20 steps west to DS Department."),
        "Civil Department": (20, 90, "Walk 20 steps east to Civil Department."),
        "GBL Department": (35, 180, "Walk 35 steps south to GBL Department.")
    },

    "Civil Department": {
        "Admin Block": (20, 270, "Walk 20 steps west to Admin Block."),
        "CRC Department": (25, 180, "Walk 25 steps south to CRC Department.")
    },

    "CRC Department": {
        "Civil Department": (25, 0, "Walk 25 steps north to Civil Department."),
        "GBL Department": (25, 270, "Walk 25 steps west to GBL Department.")
    }
}


# =========================================================
# DATA SCIENCE DEPARTMENT MAP
# =========================================================

DS_ROOMS = [
    "Main Entrance",
    "Lift (Ground Floor)",
    "DS HOD Room",
    "Office Room",
    "Girls' Rest Room",
    "DS Lab",
    "Placement Class Room",
    "Boys Washroom",
    "Lift (First Floor)",
    "201 (Class Room)",
    "Staff Room 2",
    "202 (Class Room)",
    "203 (Class Room)",
    "Washroom (Girls)",
    "Lift (Second Floor)",
    "301 (Class Room)",
    "Drink Water",
    "Staff Room 3",
    "302 (Class Room)",
    "Staff Room 1",
    "Seminar Hall"
]

DS_GRAPH = {
    "Main Entrance": {
        "Lift (Ground Floor)": (
            10, 0,
            "Walk straight 10 steps to Ground Floor Lift & Stairs."
        )
    },

    "Lift (Ground Floor)": {
        "Main Entrance": (10, 180, "Walk 10 steps to Main Entrance."),
        "DS HOD Room": (10, 270, "Turn left and walk 10 steps to DS HOD Room."),
        "Office Room": (18, 270, "Turn left and walk 18 steps to Office Room."),
        "Girls' Rest Room": (25, 270, "Turn left and walk 25 steps to Girls' Rest Room."),
        "DS Lab": (15, 90, "Turn right and walk 15 steps to DS Lab."),
        "Placement Class Room": (24, 90, "Turn right and walk 24 steps to Placement Class Room."),
        "Boys Washroom": (30, 90, "Turn right and walk 30 steps to Boys Washroom."),
        "Lift (First Floor)": (20, 0, "Take Lift or Stairs up to First Floor.")
    },

    "DS HOD Room": {
        "Lift (Ground Floor)": (10, 90, "Walk right to Lift."),
        "Office Room": (8, 270, "Walk left to Office Room.")
    },

    "Office Room": {
        "DS HOD Room": (8, 90, "Walk right to DS HOD Room."),
        "Girls' Rest Room": (7, 270, "Walk left to Girls' Rest Room.")
    },

    "Girls' Rest Room": {
        "Office Room": (7, 90, "Walk right to Office Room.")
    },

    "DS Lab": {
        "Lift (Ground Floor)": (15, 270, "Walk left to Lift."),
        "Placement Class Room": (9, 90, "Walk right to Placement Class Room.")
    },

    "Placement Class Room": {
        "DS Lab": (9, 270, "Walk left to DS Lab."),
        "Boys Washroom": (6, 90, "Walk right to Boys Washroom.")
    },

    "Boys Washroom": {
        "Placement Class Room": (6, 270, "Walk left to Placement Class Room.")
    },

    "Lift (First Floor)": {
        "Lift (Ground Floor)": (20, 180, "Go down to Ground Floor."),
        "201 (Class Room)": (15, 270, "Turn left and walk 15 steps to Room 201."),
        "Staff Room 2": (24, 270, "Turn left and walk 24 steps to Staff Room 2."),
        "202 (Class Room)": (14, 90, "Turn right and walk 14 steps to Room 202."),
        "203 (Class Room)": (22, 90, "Turn right and walk 22 steps to Room 203."),
        "Washroom (Girls)": (28, 90, "Turn right and walk 28 steps to Girls Washroom."),
        "Lift (Second Floor)": (20, 0, "Take Lift or Stairs up to Second Floor.")
    },

    "201 (Class Room)": {
        "Lift (First Floor)": (15, 90, "Walk right to Lift."),
        "Staff Room 2": (9, 270, "Walk left to Staff Room 2.")
    },

    "Staff Room 2": {
        "201 (Class Room)": (9, 90, "Walk right to Room 201.")
    },

    "202 (Class Room)": {
        "Lift (First Floor)": (14, 270, "Walk left to Lift."),
        "203 (Class Room)": (8, 90, "Walk right to Room 203.")
    },

    "203 (Class Room)": {
        "202 (Class Room)": (8, 270, "Walk left to Room 202."),
        "Washroom (Girls)": (6, 90, "Walk right to Washroom.")
    },

    "Washroom (Girls)": {
        "203 (Class Room)": (6, 270, "Walk left to Room 203.")
    },

    "Lift (Second Floor)": {
        "Lift (First Floor)": (20, 180, "Go down to First Floor."),
        "301 (Class Room)": (15, 270, "Turn left and walk 15 steps to Room 301."),
        "Drink Water": (24, 270, "Turn left and walk 24 steps to Drink Water."),
        "Staff Room 3": (10, 90, "Turn right and walk 10 steps to Staff Room 3."),
        "302 (Class Room)": (18, 90, "Turn right and walk 18 steps to Room 302."),
        "Staff Room 1": (24, 90, "Turn right and walk 24 steps to Staff Room 1."),
        "Seminar Hall": (30, 90, "Turn right and walk 30 steps to Seminar Hall.")
    },

    "301 (Class Room)": {
        "Lift (Second Floor)": (15, 90, "Walk right to Lift."),
        "Drink Water": (9, 270, "Walk left to Drink Water.")
    },

    "Drink Water": {
        "301 (Class Room)": (9, 90, "Walk right to Room 301.")
    },

    "Staff Room 3": {
        "Lift (Second Floor)": (10, 270, "Walk left to Lift."),
        "302 (Class Room)": (8, 90, "Walk right to Room 302.")
    },

    "302 (Class Room)": {
        "Staff Room 3": (8, 270, "Walk left to Staff Room 3."),
        "Staff Room 1": (6, 90, "Walk right to Staff Room 1.")
    },

    "Staff Room 1": {
        "302 (Class Room)": (6, 270, "Walk left to Room 302."),
        "Seminar Hall": (6, 90, "Walk right to Seminar Hall.")
    },

    "Seminar Hall": {
        "Staff Room 1": (6, 270, "Walk left to Staff Room 1.")
    }
}


# =========================================================
# STANDARD DEPARTMENT MAP GENERATOR
# =========================================================

def build_standard_dept(first_ground_room):

    rooms = [
        "Lift (Ground Floor)",
        first_ground_room,
        "102 Classroom",
        "Office Room",
        "HOD Room",
        "Lift (First Floor)",
        "201 Classroom",
        "202 Classroom",
        "203 Classroom",
        "Lab - I",
        "Lift (Second Floor)",
        "301 Classroom",
        "302 Classroom",
        "303 Classroom",
        "Staff Room"
    ]

    graph = {
        "Lift (Ground Floor)": {
            first_ground_room: (10, 90, f"Walk right 10 steps to {first_ground_room}."),
            "102 Classroom": (16, 90, "Walk right 16 steps to 102 Classroom."),
            "Office Room": (22, 90, "Walk right 22 steps to Office Room."),
            "HOD Room": (28, 90, "Walk right 28 steps to HOD Room."),
            "Lift (First Floor)": (20, 0, "Go up via Lift or Stairs to First Floor.")
        },

        first_ground_room: {
            "Lift (Ground Floor)": (10, 270, "Walk left to Lift."),
            "102 Classroom": (6, 90, "Walk right to 102 Classroom.")
        },

        "102 Classroom": {
            first_ground_room: (6, 270, f"Walk left to {first_ground_room}."),
            "Office Room": (6, 90, "Walk right to Office Room.")
        },

        "Office Room": {
            "102 Classroom": (6, 270, "Walk left to 102 Classroom."),
            "HOD Room": (6, 90, "Walk right to HOD Room.")
        },

        "HOD Room": {
            "Office Room": (6, 270, "Walk left to Office Room.")
        },

        "Lift (First Floor)": {
            "Lift (Ground Floor)": (20, 180, "Go down to Ground Floor."),
            "201 Classroom": (10, 90, "Walk right 10 steps to 201 Classroom."),
            "202 Classroom": (16, 90, "Walk right 16 steps to 202 Classroom."),
            "203 Classroom": (22, 90, "Walk right 22 steps to 203 Classroom."),
            "Lab - I": (28, 90, "Walk right 28 steps to Lab - I."),
            "Lift (Second Floor)": (20, 0, "Go up via Lift or Stairs to Second Floor.")
        },

        "201 Classroom": {
            "Lift (First Floor)": (10, 270, "Walk left to Lift."),
            "202 Classroom": (6, 90, "Walk right to 202 Classroom.")
        },

        "202 Classroom": {
            "201 Classroom": (6, 270, "Walk left to 201 Classroom."),
            "203 Classroom": (6, 90, "Walk right to 203 Classroom.")
        },

        "203 Classroom": {
            "202 Classroom": (6, 270, "Walk left to 202 Classroom."),
            "Lab - I": (6, 90, "Walk right to Lab - I.")
        },

        "Lab - I": {
            "203 Classroom": (6, 270, "Walk left to 203 Classroom.")
        },

        "Lift (Second Floor)": {
            "Lift (First Floor)": (20, 180, "Go down to First Floor."),
            "301 Classroom": (10, 90, "Walk right 10 steps to 301 Classroom."),
            "302 Classroom": (16, 90, "Walk right 16 steps to 302 Classroom."),
            "303 Classroom": (22, 90, "Walk right 22 steps to 303 Classroom."),
            "Staff Room": (28, 90, "Walk right 28 steps to Staff Room.")
        },

        "301 Classroom": {
            "Lift (Second Floor)": (10, 270, "Walk left to Lift."),
            "302 Classroom": (6, 90, "Walk right to 302 Classroom.")
        },

        "302 Classroom": {
            "301 Classroom": (6, 270, "Walk left to 301 Classroom."),
            "303 Classroom": (6, 90, "Walk right to 303 Classroom.")
        },

        "303 Classroom": {
            "302 Classroom": (6, 270, "Walk left to 302 Classroom."),
            "Staff Room": (6, 90, "Walk right to Staff Room.")
        },

        "Staff Room": {
            "303 Classroom": (6, 270, "Walk left to 303 Classroom.")
        }
    }

    return {
        "rooms": rooms,
        "graph": graph
    }


# =========================================================
# HOSPITAL MAP
# =========================================================

HOSPITAL_ROOMS = [
    "Main Entrance",
    "Lifts (1st Floor)",
    "Radiology (X-Ray, CT, MRI)",
    "Trauma Care",
    "Emergency (24x7)",
    "Pharmacy",
    "Consultation Rooms",
    "Blood Bank",

    "Lifts (2nd Floor)",
    "Private Rooms",
    "General Ward",
    "Pediatric Ward",
    "Maternity Ward",
    "Isolation Ward",

    "Lifts (3rd Floor)",
    "Neurology",
    "Cardiology",
    "ICU",
    "Operation Theatre (OT)",
    "Recovery Room",
    "Dialysis Unit",

    "Lifts (4th Floor)",
    "Training Room",
    "Conference Hall",
    "Research Lab",
    "Administration Office",
    "IT Support",
    "Records Archive"
]


HOSPITAL_GRAPH = {

    "Main Entrance": {
        "Lifts (1st Floor)": (10, 0, "Walk straight 10 steps to 1st Floor Lifts.")
    },

    "Lifts (1st Floor)": {
        "Main Entrance": (10, 180, "Walk 10 steps to Main Entrance."),
        "Radiology (X-Ray, CT, MRI)": (12, 270, "Turn left to Radiology."),
        "Trauma Care": (20, 270, "Turn left to Trauma Care."),
        "Emergency (24x7)": (28, 270, "Turn left to Emergency 24x7."),
        "Pharmacy": (12, 90, "Turn right to Pharmacy."),
        "Consultation Rooms": (20, 90, "Turn right to Consultation Rooms."),
        "Blood Bank": (28, 90, "Turn right to Blood Bank."),
        "Lifts (2nd Floor)": (20, 0, "Take Lift to 2nd Floor General Care.")
    },

    "Radiology (X-Ray, CT, MRI)": {
        "Lifts (1st Floor)": (12, 90, "Walk right to Lifts."),
        "Trauma Care": (8, 270, "Walk left to Trauma Care.")
    },

    "Trauma Care": {
        "Radiology (X-Ray, CT, MRI)": (8, 90, "Walk right to Radiology."),
        "Emergency (24x7)": (8, 270, "Walk left to Emergency.")
    },

    "Emergency (24x7)": {
        "Trauma Care": (8, 90, "Walk right to Trauma Care.")
    },

    "Pharmacy": {
        "Lifts (1st Floor)": (12, 270, "Walk left to Lifts."),
        "Consultation Rooms": (8, 90, "Walk right to Consultation Rooms.")
    },

    "Consultation Rooms": {
        "Pharmacy": (8, 270, "Walk left to Pharmacy."),
        "Blood Bank": (8, 90, "Walk right to Blood Bank.")
    },

    "Blood Bank": {
        "Consultation Rooms": (8, 270, "Walk left to Consultation Rooms.")
    },

    "Lifts (2nd Floor)": {
        "Lifts (1st Floor)": (20, 180, "Take Lift down to 1st Floor."),
        "Private Rooms": (14, 270, "Turn left to Private Rooms."),
        "General Ward": (24, 270, "Turn left to General Ward."),
        "Pediatric Ward": (12, 90, "Turn right to Pediatric Ward."),
        "Maternity Ward": (20, 90, "Turn right to Maternity Ward."),
        "Isolation Ward": (28, 90, "Turn right to Isolation Ward."),
        "Lifts (3rd Floor)": (20, 0, "Take Lift to 3rd Floor Advanced Care.")
    },

    "Private Rooms": {
        "Lifts (2nd Floor)": (14, 90, "Walk right to Lifts."),
        "General Ward": (10, 270, "Walk left to General Ward.")
    },

    "General Ward": {
        "Private Rooms": (10, 90, "Walk right to Private Rooms.")
    },

    "Pediatric Ward": {
        "Lifts (2nd Floor)": (12, 270, "Walk left to Lifts."),
        "Maternity Ward": (8, 90, "Walk right to Maternity Ward.")
    },

    "Maternity Ward": {
        "Pediatric Ward": (8, 270, "Walk left to Pediatric Ward."),
        "Isolation Ward": (8, 90, "Walk right to Isolation Ward.")
    },

    "Isolation Ward": {
        "Maternity Ward": (8, 270, "Walk left to Maternity Ward.")
    },

    "Lifts (3rd Floor)": {
        "Lifts (2nd Floor)": (20, 180, "Take Lift down to 2nd Floor."),
        "Neurology": (12, 270, "Turn left to Neurology."),
        "Cardiology": (20, 270, "Turn left to Cardiology."),
        "ICU": (28, 270, "Turn left to ICU."),
        "Operation Theatre (OT)": (12, 90, "Turn right to Operation Theatre."),
        "Recovery Room": (20, 90, "Turn right to Recovery Room."),
        "Dialysis Unit": (28, 90, "Turn right to Dialysis Unit."),
        "Lifts (4th Floor)": (20, 0, "Take Lift to 4th Floor Administration.")
    },

    "Neurology": {
        "Lifts (3rd Floor)": (12, 90, "Walk right to Lifts."),
        "Cardiology": (8, 270, "Walk left to Cardiology.")
    },

    "Cardiology": {
        "Neurology": (8, 90, "Walk right to Neurology."),
        "ICU": (8, 270, "Walk left to ICU.")
    },

    "ICU": {
        "Cardiology": (8, 90, "Walk right to Cardiology.")
    },

    "Operation Theatre (OT)": {
        "Lifts (3rd Floor)": (12, 270, "Walk left to Lifts."),
        "Recovery Room": (8, 90, "Walk right to Recovery Room.")
    },

    "Recovery Room": {
        "Operation Theatre (OT)": (8, 270, "Walk left to OT."),
        "Dialysis Unit": (8, 90, "Walk right to Dialysis Unit.")
    },

    "Dialysis Unit": {
        "Recovery Room": (8, 270, "Walk left to Recovery Room.")
    },

    "Lifts (4th Floor)": {
        "Lifts (3rd Floor)": (20, 180, "Take Lift down to 3rd Floor."),
        "Training Room": (12, 270, "Turn left to Training Room."),
        "Conference Hall": (20, 270, "Turn left to Conference Hall."),
        "Research Lab": (28, 270, "Turn left to Research Lab."),
        "Administration Office": (12, 90, "Turn right to Administration Office."),
        "IT Support": (20, 90, "Turn right to IT Support."),
        "Records Archive": (28, 90, "Turn right to Records Archive.")
    },

    "Training Room": {
        "Lifts (4th Floor)": (12, 90, "Walk right to Lifts."),
        "Conference Hall": (8, 270, "Walk left to Conference Hall.")
    },

    "Conference Hall": {
        "Training Room": (8, 90, "Walk right to Training Room."),
        "Research Lab": (8, 270, "Walk left to Research Lab.")
    },

    "Research Lab": {
        "Conference Hall": (8, 90, "Walk right to Conference Hall.")
    },

    "Administration Office": {
        "Lifts (4th Floor)": (12, 270, "Walk left to Lifts."),
        "IT Support": (8, 90, "Walk right to IT Support.")
    },

    "IT Support": {
        "Administration Office": (8, 270, "Walk left to Admin Office."),
        "Records Archive": (8, 90, "Walk right to Records Archive.")
    },

    "Records Archive": {
        "IT Support": (8, 270, "Walk left to IT Support.")
    }
}


# =========================================================
# MALL MAP
# =========================================================

MALL_ROOMS = [
    "Main Entrance",
    "Atrium (1st Floor)",
    "Sports & Toys",
    "Supermarket",
    "Cafeteria & Cafe",
    "Pharmacy",

    "Atrium (2nd Floor)",
    "Men's Fashion",
    "Women's Fashion",
    "Beauty & Personal Care",
    "Health & Wellness",

    "Atrium (3rd Floor)",
    "Home Decor & Furnishings",
    "Fashion & Lifestyle",
    "Electronics & Gadgets",
    "Sports & Fitness",

    "Food Court (4th Floor)",
    "Kids Play Area",
    "Gaming Zone",
    "Multiplex Cinema",
    "Events Hall"
]


MALL_GRAPH = {

    "Main Entrance": {
        "Atrium (1st Floor)": (10, 0, "Walk straight 10 steps into 1st Floor Atrium.")
    },

    "Atrium (1st Floor)": {
        "Main Entrance": (10, 180, "Walk 10 steps to Main Entrance."),
        "Sports & Toys": (14, 270, "Turn left to Sports & Toys."),
        "Supermarket": (24, 270, "Turn left to Supermarket."),
        "Cafeteria & Cafe": (14, 90, "Turn right to Cafeteria & Cafe."),
        "Pharmacy": (24, 90, "Turn right to Pharmacy."),
        "Atrium (2nd Floor)": (20, 0, "Take Escalator or Lift to 2nd Floor.")
    },

    "Sports & Toys": {
        "Atrium (1st Floor)": (14, 90, "Walk right to Atrium."),
        "Supermarket": (10, 270, "Walk left to Supermarket.")
    },

    "Supermarket": {
        "Sports & Toys": (10, 90, "Walk right to Sports & Toys.")
    },

    "Cafeteria & Cafe": {
        "Atrium (1st Floor)": (14, 270, "Walk left to Atrium."),
        "Pharmacy": (10, 90, "Walk right to Pharmacy.")
    },

    "Pharmacy": {
        "Cafeteria & Cafe": (10, 270, "Walk left to Cafeteria.")
    },

    "Atrium (2nd Floor)": {
        "Atrium (1st Floor)": (20, 180, "Take Escalator down to 1st Floor."),
        "Men's Fashion": (14, 270, "Turn left to Men's Fashion."),
        "Women's Fashion": (24, 270, "Turn left to Women's Fashion."),
        "Beauty & Personal Care": (14, 90, "Turn right to Beauty & Personal Care."),
        "Health & Wellness": (24, 90, "Turn right to Health & Wellness."),
        "Atrium (3rd Floor)": (20, 0, "Take Escalator or Lift to 3rd Floor.")
    },

    "Men's Fashion": {
        "Atrium (2nd Floor)": (14, 90, "Walk right to Atrium."),
        "Women's Fashion": (10, 270, "Walk left to Women's Fashion.")
    },

    "Women's Fashion": {
        "Men's Fashion": (10, 90, "Walk right to Men's Fashion.")
    },

    "Beauty & Personal Care": {
        "Atrium (2nd Floor)": (14, 270, "Walk left to Atrium."),
        "Health & Wellness": (10, 90, "Walk right to Health & Wellness.")
    },

    "Health & Wellness": {
        "Beauty & Personal Care": (10, 270, "Walk left to Beauty Care.")
    },

    "Atrium (3rd Floor)": {
        "Atrium (2nd Floor)": (20, 180, "Take Escalator down to 2nd Floor."),
        "Home Decor & Furnishings": (14, 270, "Turn left to Home Decor."),
        "Fashion & Lifestyle": (24, 270, "Turn left to Fashion & Lifestyle."),
        "Electronics & Gadgets": (14, 90, "Turn right to Electronics & Gadgets."),
        "Sports & Fitness": (24, 90, "Turn right to Sports & Fitness."),
        "Food Court (4th Floor)": (20, 0, "Take Escalator or Lift to 4th Floor Food Court.")
    },

    "Home Decor & Furnishings": {
        "Atrium (3rd Floor)": (14, 90, "Walk right to Atrium."),
        "Fashion & Lifestyle": (10, 270, "Walk left to Fashion & Lifestyle.")
    },

    "Fashion & Lifestyle": {
        "Home Decor & Furnishings": (10, 90, "Walk right to Home Decor.")
    },

    "Electronics & Gadgets": {
        "Atrium (3rd Floor)": (14, 270, "Walk left to Atrium."),
        "Sports & Fitness": (10, 90, "Walk right to Sports & Fitness.")
    },

    "Sports & Fitness": {
        "Electronics & Gadgets": (10, 270, "Walk left to Electronics.")
    },

    "Food Court (4th Floor)": {
        "Atrium (3rd Floor)": (20, 180, "Take Escalator down to 3rd Floor."),
        "Kids Play Area": (14, 270, "Turn left to Kids Play Area."),
        "Gaming Zone": (24, 270, "Turn left to Gaming Zone."),
        "Multiplex Cinema": (14, 90, "Turn right to Multiplex Cinema."),
        "Events Hall": (24, 90, "Turn right to Events Hall.")
    },

    "Kids Play Area": {
        "Food Court (4th Floor)": (14, 90, "Walk right to Food Court."),
        "Gaming Zone": (10, 270, "Walk left to Gaming Zone.")
    },

    "Gaming Zone": {
        "Kids Play Area": (10, 90, "Walk right to Kids Play Area.")
    },

    "Multiplex Cinema": {
        "Food Court (4th Floor)": (14, 270, "Walk left to Food Court."),
        "Events Hall": (10, 90, "Walk right to Events Hall.")
    },

    "Events Hall": {
        "Multiplex Cinema": (10, 270, "Walk left to Multiplex Cinema.")
    }
}


# =========================================================
# PLACES DATABASE
# =========================================================

PLACES_DB = {

    "College": [
        {
            "id": "pesce_mandya",
            "name": "PES College of Engineering, Mandya",
            "lat": 12.5235,
            "lon": 76.8950,

            "departments": {

                "Full Campus Map": {
                    "rooms": CAMPUS_ROOMS,
                    "graph": CAMPUS_GRAPH,
                    "img": "/static/maps/college_full.png"
                },

                "Data Science": {
                    "rooms": DS_ROOMS,
                    "graph": DS_GRAPH,
                    "img": "/static/maps/dept_ds.png"
                },

                "EEE Department": {
                    **build_standard_dept("101 Classroom"),
                    "img": "/static/maps/dept_eee.png"
                },

                "Civil Department": {
                    **build_standard_dept("101 Classroom"),
                    "img": "/static/maps/dept_civil.png"
                },

                "IS Department": {
                    **build_standard_dept("101 Classroom"),
                    "img": "/static/maps/dept_is.png"
                },

                "GBL Department": {
                    **build_standard_dept("Principle Room"),
                    "img": "/static/maps/dept_gbl.png"
                },

                "CRC Department": {
                    **build_standard_dept("101 Classroom"),
                    "img": "/static/maps/dept_crc.png"
                }
            }
        }
    ],

    "Hospital": [
        {
            "id": "grand_city_hospital",
            "name": "Grand City Hospital, Mandya",
            "lat": 12.5265,
            "lon": 76.9015,

            "departments": {

                "Full Hospital Map": {
                    "rooms": HOSPITAL_ROOMS,
                    "graph": HOSPITAL_GRAPH,
                    "img": "/static/maps/hospital_full.png"
                }
            }
        }
    ],

    "Mall": [
        {
            "id": "mall_of_mandya",
            "name": "Mall of Mandya",
            "lat": 12.5225,
            "lon": 76.8975,

            "departments": {

                "Full Mall Directory": {
                    "rooms": MALL_ROOMS,
                    "graph": MALL_GRAPH,
                    "img": "/static/maps/mall_full.png"
                }
            }
        }
    ]
}


# =========================================================
# HAVERSINE DISTANCE CALCULATION
# =========================================================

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

    return round(
        R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))),
        2
    )


# =========================================================
# DIJKSTRA SHORTEST PATH ALGORITHM
# =========================================================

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


# =========================================================
# HOME PAGE
# =========================================================

@app.get("/", response_class=HTMLResponse)
async def home():

    with open("templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())


# =========================================================
# NEARBY PLACES API
# =========================================================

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

    return JSONResponse(content={
        "places": result
    })


# =========================================================
# ROOMS API
# =========================================================

@app.get("/api/rooms")
async def get_rooms(
    category: str = "College",
    place_id: str = "",
    department: str = ""
):

    for p in PLACES_DB.get(category, []):

        if p["id"] == place_id:

            dept_data = p["departments"].get(department, {})

            return JSONResponse(content={
                "rooms": dept_data.get("rooms", []),
                "img": dept_data.get("img", "")
            })

    return JSONResponse(content={
        "rooms": [],
        "img": ""
    })


# =========================================================
# NAVIGATION API
# =========================================================

@app.get("/api/navigate")
async def navigate(
    category: str = "College",
    place_id: str = "",
    department: str = "",
    start: str = "",
    end: str = ""
):

    if not start or not end:

        return JSONResponse(content={
            "status": "error",
            "message": "Please select both Start and Destination."
        })

    if start == end:

        return JSONResponse(content={
            "status": "arrived",
            "message": "You are already at this location."
        })

    for p in PLACES_DB.get(category, []):

        if p["id"] == place_id:

            graph = p["departments"].get(department, {}).get("graph", {})

            path, total_steps = dijkstra_shortest_path(
                graph,
                start,
                end
            )

            if path:

                return JSONResponse(content={
                    "status": "success",
                    "algorithm": "Dijkstra's Shortest Path",
                    "total_steps": total_steps,
                    "waypoints": path
                })

            return JSONResponse(content={
                "status": "error",
                "message": "Path not mapped."
            })

    return JSONResponse(content={
        "status": "error",
        "message": "Place not found."
    })


# =========================================================
# RUN FASTAPI SERVER
# =========================================================

if __name__ == "__main__":

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )
