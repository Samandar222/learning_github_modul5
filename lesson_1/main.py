# import psycopg2


db_info = {
    "database":"n70",
    "user":"postgres",
    "password":"123",
    "host":"localhost",
    "port":5432
}

# conn = psycopg2.connect(**db_info)

# cur = conn.cursor()


# post_list_query = '''select * from post  order by id limit 10;'''

# get_post_query = '''select * from post where id = 15;'''

# cur.execute(get_post_query)



# post_data = cur.fetchall()


# post_data = cur.fetchone()

# print(post_data)

# # for post in post_data:
# #     print(post)
    

# last_post_query = '''select * from post order by id desc limit 1;'''
# cur.execute(last_post_query)


# print(cur.fetchone())

# insert_post_query = '''
#     insert into post(title,user_id,caption)
#     values('test',2,'asdasdasds') returning *;
# '''
    
# cur.execute(insert_post_query)
# conn.commit()


# create_table_query = """create table person(

#     id serial primary key,
#     first_name varchar(155) not null,
#     last_name varchar(255) not null,
#     age int check (age > 0),
#     email varchar(255) not null unique    
# );
# """

# cur.execute(create_table_query)
# conn.commit()

# print('Table successfully created ! ')


# cur.close()
# conn.close()














