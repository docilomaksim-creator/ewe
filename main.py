import sqlite3

conn = sqlite3.connect("AnimalKingdom.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Animals (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Nazva_zvira TEXT,
    Tip_zvira TEXT
)
""")

animals = [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець")
]

cursor.executemany(
    "INSERT INTO Animals (Nazva_zvira, Tip_zvira) VALUES (?, ?)",
    animals
)

cursor.execute("""
UPDATE Animals
SET Nazva_zvira = 'Сокіл'
WHERE Nazva_zvira = 'Орел'
""")

print("Ссавці:")
cursor.execute("""
SELECT * FROM Animals
WHERE Tip_zvira = 'Ссавець'
""")
for row in cursor.fetchall():
    print(row)

print("\nВсі записи:")
cursor.execute("SELECT * FROM Animals")
for row in cursor.fetchall():
    print(row)

conn.commit()

conn.close()