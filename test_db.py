from core.database import (
    get_connection,
    add_note,
    get_notes
)

connection = get_connection()

if connection:
    print("Database Connected Successfully!")
    connection.close()

    result = add_note(
        "یادداشت آزمایشی ویرا",
        "این اولین یادداشت آزمایشی VIRA است."
    )

    if result:
        print("Note Saved Successfully!")

    notes = get_notes()
    print("Total Notes:", len(notes))

    for note in notes:
        print(note["title"])

else:
    print("Database Connection Failed!")