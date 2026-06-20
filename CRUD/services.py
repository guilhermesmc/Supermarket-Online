import psycopg2, bcrypt, os
from dotenv import load_dotenv
from psycopg2 import OperationalError, pool

load_dotenv()

host = os.getenv("host")
database = os.getenv("database")
user = os.getenv("user")
password = os.getenv("password")

    # MAS NÃO SOBE ELE PRO REPO, adiciona ele no .gitignore
try:
    my_pool = pool.ThreadedConnectionPool(
                minconn=1,
                maxconn=20,
                host=host,
                database=database,
                user=user,
                password=password
        )
    print("Conexão estabelecida com sucesso!")
    
except OperationalError as e:
    print(e)
    my_pool = None

def get_connection():
    if my_pool is None:
        raise Exception("O pool de conexões nao foi inicializado!")
    return my_pool.getconn()

def put_connection(connection):
    if my_pool and connection:
        my_pool.putconn(connection)

conn = get_connection()
cursor = conn.cursor()

password = "72762074"
#values = {
#    "nome": "icaro",
#    "email": "pingaro@gmail.com",
#    "password": f"{bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')}"
# }

def insert(table_name: str, values: dict):
    cursor = None
    if not conn.closed:
        try:
            cursor = conn.cursor()
        except Exception as e:
            print(e)
            raise(e)
    else:
        raise ("Conexao fechada!")

    cols = ", ".join(values.keys())
    format_values = [f"'{x}'" for x in values.values()]
    values = ", ".join(format_values)   

    operation = 'INSERT INTO {0}({1}) VALUES ({2})'.format(table_name, cols, values)
    try:
        cursor.execute(operation)

        print(f"Registro criado com sucesso!")
        cursor.close()
        conn.commit()
        put_connection(conn)

    except psycopg2.IntegrityError:
        print("Registro já existente.")
    except Exception as e:
        print(e)

def read(nome_coluna, tabela):
    try:
        operation = f'SELECT {nome_coluna} FROM {tabela}'
        cursor.execute(operation)

        result = cursor.fetchall()
        print(result)

        cursor.close()
        put_connection(conn)

    except psycopg2.errors.UndefinedColumn:
        print("Esta coluna nao foi encontrada!")

def update(tabela, nome_coluna, novo_dado, id):
    operation = f'UPDATE {tabela} SET {nome_coluna} = %s WHERE id = %s'
    cursor.execute(operation, (novo_dado, id))

    print("O item foi atualizado com sucesso!")

    if cursor.rowcount == 0:
        raise ValueError(f"Nao existe nenhum item com id {id}")
    
    cursor.close()
    conn.commit()
    put_connection(conn)

def delete(tabela, nome_coluna, novo_dado, numero_delete):
    counter = f'SELECT count({nome_coluna}) FROM {tabela} WHERE {nome_coluna} = %s'
    cursor.execute(counter, (novo_dado,))
    
    count = cursor.fetchall()
    
    if len(count) > numero_delete:
        raise ValueError

    operation = f'DELETE FROM {tabela} WHERE {nome_coluna} = %s'
    cursor.execute(operation, (novo_dado,))

    if cursor.rowcount == 0:
        raise ValueError(f"Nao existe nenhum item com a identificacao: {novo_dado}!")

    print(f"Você deletou com sucesso!")
    
    cursor.close()
    conn.commit()
    put_connection(conn)
