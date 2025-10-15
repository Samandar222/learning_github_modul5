# from main import db_info
# import psycopg2

# class Person:
#     def __init__(self, first_name, last_name, age, email, id=None):
#         self.id = id
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         self.email = email

#     @staticmethod
#     def _connect():
#         return psycopg2.connect(**db_info)

#     @staticmethod
#     def create_table():
#         query = """
#         CREATE TABLE IF NOT EXISTS person (
#             id SERIAL PRIMARY KEY,
#             first_name VARCHAR(155) NOT NULL,
#             last_name VARCHAR(255) NOT NULL,
#             age INT CHECK (age > 0),
#             email VARCHAR(255) NOT NULL UNIQUE
#         );
#         """
#         conn = Person._connect()
#         cur = conn.cursor()
#         cur.execute(query)
#         conn.commit()
#         cur.close()
#         conn.close()

#     def save(self):
#         conn = Person._connect()
#         cur = conn.cursor()
#         if self.id is None:
#             query = """
#                 INSERT INTO person (first_name, last_name, age, email)
#                 VALUES (%s, %s, %s, %s)
#                 RETURNING id;
#             """
#             cur.execute(query, (self.first_name, self.last_name, self.age, self.email))
#             self.id = cur.fetchone()[0]
#         else:
#             query = """
#                 UPDATE person
#                 SET first_name = %s,
#                     last_name = %s,
#                     age = %s,
#                     email = %s
#                 WHERE id = %s;
#             """
#             cur.execute(query, (self.first_name, self.last_name, self.age, self.email, self.id))
#         conn.commit()
#         cur.close()
#         conn.close()

#     @staticmethod
#     def get_all_person():
#         conn = Person._connect()
#         cur = conn.cursor()
#         query = "SELECT id, first_name, last_name, age, email FROM person;"
#         cur.execute(query)
#         rows = cur.fetchall()
#         cur.close()
#         conn.close()
#         return [Person(id=row[0], first_name=row[1], last_name=row[2], age=row[3], email=row[4]) for row in rows]

#     @staticmethod
#     def get_person(person_id):
#         conn = Person._connect()
#         cur = conn.cursor()
#         query = "SELECT id, first_name, last_name, age, email FROM person WHERE id = %s;"
#         cur.execute(query, (person_id,))
#         row = cur.fetchone()
#         cur.close()
#         conn.close()
#         if row:
#             return Person(id=row[0], first_name=row[1], last_name=row[2], age=row[3], email=row[4])
#         return None


from decimal import Decimal

kurs = Decimal(input("1 USD = necha UZS? "))
miqdor = Decimal(input("Qancha pul change qilmoqchisiz? "))
yo_nalish = input("USD -> UZS uchun 1, UZS -> USD uchun 2 ni kiriting: ")
if yo_nalish == "1":
    natija = miqdor * kurs
    print(f"{miqdor} USD = {natija} UZS")
elif yo_nalish == "2":
    natija = miqdor / kurs
    print(f"{miqdor} UZS = {natija:.2f} USD")
else:
    print("Notogri tanlov!")
