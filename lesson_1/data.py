from main import db_info
import psycopg2

# conn = None

# try:
#     conn = psycopg2.connect(**db_info)
#     cur = conn.cursor()
#     post_list_query = '''select * from post  order by id limit 10;'''
    

#     cur.execute(post_list_query)
#     print(cur.fetchall())
        
# except psycopg2.errors.ProgrammingError as e:
#     print(e)
    
# finally:
#     if conn:
#         cur.close()
#         conn.close()
    

# with psycopg2.connect(**db_info) as conn:
#     with conn.cursor() as cur:
#        first_name = input('Enter your First Name : ')
#        last_name = input('Enter your Last Name:  ')
#        age = int(input('Enter your age :  '))
#        email = input('Enter your Email : ')
       
#        insert_person_query = '''
#             insert into person(first_name,last_name,age,email)
#             values(%s,%s,%s,%s);
#        '''
       
#        person_data = (first_name,last_name,age,email)
#        cur.execute(insert_person_query,person_data)
#        print('Person added')
       
       
       


# select * from person where id = %s;



# print(0.1 + 0.2 + 0.3)

from decimal import Decimal ,getcontext

# result = Decimal('0.1') + Decimal('0.2') + Decimal('0.3')
# print(result)

# getcontext().prec = 3

# x = Decimal('3')
# y = Decimal('7')

# result = x / y

# print(result)

# PI  = Decimal('3.14159265')

# print(PI.quantize(Decimal('5.001')))


# from decimal import Decimal, ROUND_DOWN, ROUND_UP

# x = Decimal('2.7189')

# print(x.quantize(Decimal('0.01'), rounding=ROUND_DOWN))  # pastga
# print(x.quantize(Decimal('0.01'), rounding=ROUND_UP))    # tepaga



# total_price = int(input('Total Price : '))
# tax = int(input('Tax : ')) / 100

# price = 10_000
# tax = 0.03


# # 10_000

# # 12% 

# total_price = price * (1 + tax)

# print(total_price)


usd_to_uz = Decimal('12080')

usd_cash = Decimal('87.25')



class Person:
    pass




john = Person('John','Doe','25','john@gmail.com')
john.save()

Person.get_person_list()

Person.get_person()

