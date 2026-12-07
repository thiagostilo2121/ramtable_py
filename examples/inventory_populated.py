from ramtable import Table

inventory = Table(
    name="inventory",
    columns={
        "code": str,
        "description": str,
        "quantity": int,
        "active": bool,
    },
)

inventory.rows.insert_many(
    [
        {
            "code": "A-10",
            "description": "Notebook",
            "quantity": 12,
            "active": True,
        },
        {
            "code": "B-2",
            "description": "Mechanical pencil",
            "quantity": 3,
            "active": False,
        },
        {
            "code": "C-7",
            "description": "Notebook cover",
            "quantity": 1,
            "active": True,
        },
    ]
)
