import psycopg2, os
from dotenv import load_dotenv
from psycopg2 import OperationalError, pool

#carrega as informações na .env
load_dotenv()
# Resgata as informações do .env e guarda nas variáveis de suas respectivas funções 
host = os.getenv("host")
database = os.getenv("database")
user = os.getenv("user")
password = os.getenv("password")

#cria uma pool de conexão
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

#função para pegar uma conexão da pool
def get_connection():
    if my_pool is None:
        raise Exception("O pool de conexões nao foi inicializado!")
    return my_pool.getconn()

#devolve a conexão para a pool
def put_connection(connection):
    if my_pool and connection:
        my_pool.putconn(connection)

conn = get_connection()
cursor = conn.cursor()

#Função create do CRUD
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

#Função Read do CRUD
def read(parameter, tabela, filtro, dado):
    cursor = None
    conn = None

    if conn is None:
        conn = get_connection()
    if not conn.closed:
        try:
            cursor = conn.cursor()
        except Exception as e:
            raise(e)
    else:
        raise ("Conexao fechada!")
    try:
        operation = f'SELECT {parameter} FROM {tabela} WHERE {filtro} = %s'
        cursor.execute(operation, (dado,))

        get_row = cursor.fetchone()
        get_all = cursor.fetchall()
        
    except psycopg2.errors.UndefinedColumn:
        print("Esta coluna nao foi encontrada!")

    cursor.close()
    put_connection(conn)
    return get_row, get_all
#Função Update do CRUD
def update(tabela, nome_coluna, novo_dado, id):
    operation = f'UPDATE {tabela} SET {nome_coluna} = %s WHERE id = %s'
    cursor.execute(operation, (novo_dado, id))

    print("O item foi atualizado com sucesso!")

    if cursor.rowcount == 0:
        raise ValueError(f"Nao existe nenhum item com id {id}")
    
    cursor.close()
    conn.commit()
    put_connection(conn)

#função DELETE do CRUD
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