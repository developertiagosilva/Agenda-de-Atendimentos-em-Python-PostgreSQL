import psycopg2


def conectar():

    try:
        conexao = psycopg2.connect(
            host="localhost",
            database="agenda",
            user="postgres",
            password="0001"
        )

        return conexao

    except psycopg2.Error as e:
        print(f"Erro: {e}")
        return None


def criar_tabela():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS atendimentos (
            id SERIAL PRIMARY KEY,
            cliente VARCHAR(100),
            servico VARCHAR(100),
            data_vencimento VARCHAR(30),
            status VARCHAR(30)
        )
    """)

    conexao.commit()

    print("Tabela OK")

    cursor.close()
    conexao.close()


def inserir_atendimento(cliente, servico, data_vencimento, status):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO atendimentos
        (cliente, servico, data_vencimento, status)

        VALUES (%s, %s, %s, %s)
    """, (cliente, servico, data_vencimento, status))

    conexao.commit()

    print("Atendimento cadastrado com sucesso!")

    cursor.close()
    conexao.close()
    
def listar_atendimentos():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM atendimentos
    """)

    atendimentos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return atendimentos


if __name__ == "__main__":
    criar_tabela()