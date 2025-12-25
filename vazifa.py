import psycopg2


def get_connection():
    return psycopg2.connect(

        dbname='cars',
        user='postgres',
        password="0808",
        host='localhost',
        port=5432
    )


def type_cars():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute('''
    CREATE TABLE car_type(
    id serial PRIMARY KEY,
    name varchar(50) unique)
    ''')
    connect.commit()


def cars():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute('''
    CREATE TABLE car(
    id serial PRIMARY KEY,
    name varchar(50) unique,
    type_id int REFERENCES car_type(id),
    year int,
    price int check(price>0),
    is_sold bool default false)''')
    connect.commit()


def customers():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute('''
    CREATE TABLE customers(
    id serial PRIMARY KEY,
    full_name varchar(100) unique,
    phone varchar(20))''')
    connect.commit()

def sales():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute('''
    CREATE TABLE sales(
    id serial PRIMARY KEY,
    car_id int REFERENCES car(id),
    customer_id int REFERENCES customers(id),
    sale_date date)''')
    connect.commit()
# sales()
# type_cars()
# cars()
# customers()
# sales()
