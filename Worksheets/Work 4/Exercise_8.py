t = [{"course_name": "Mustermann", "first course_name": ["Max", "Ludwig" ], "appellation": "Herr",
        "street": ("Esplanade", 10), "code": 85049, "city": "Ingolstadt", "active": True},
     {"course_name": "Castro", "first course_name": [ "Enrique", "Max" ], "appellation": "Presidente",
        "street": ("Plaza Major", 1), "code": 8411, "city": "Havanna", "active": False},
     {"course_name": "Lopez", "first course_name": [ "Jennifer" ], "street": ("Ocean Drive", 6), "city": "Miami", "active": True}
]

def actives(persons: list) -> dict:
    # status = {}
    # for item in persons:
    #     status[item["course_name"]] = item["active"]
    # return status

    status = {"active": 0, "non active": 0}
    for person in persons:
        if person["active"]:
            status["active"] += 1
        else:
            status["non active"] += 1

    return status

status = actives(t)
print(status)