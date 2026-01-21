import sqlite3

def abrir_conexao():
    return sqlite3.connect("sistema_tarefa.db")

def iniciar_banco_de_dados():
    with abrir_conexao() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS tarefas(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
                     )
                     """)
        print ("BANCO DE DADOS INICIADO!")

def adicionar_tarefa(nome_tarefa):
    try:
        with abrir_conexao() as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO tarefas (nome) VALUES (?)', (nome_tarefa,))
            conn.commit()
        print("DEU CERTO A INSERÇÃO NO BANCO DE DADOS!")
        return True
    except sqlite3.Error as error:
        print (f" DEU ERRADO A INSERÇÃO NO BANCO DE DADOS:{error}")
        return False
    

def listar_tarefas():
    with abrir_conexao() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tarefas")
        return cursor.fetchall()
    
def excluir_tarefa_pelo_id(id_tarefa):
    try:
        with abrir_conexao() as conn:
             cursor = conn.cursor()
             cursor.execute("DELETE FROM tarefas WHERE id = ?",(id_tarefa))
             conn.commit()
             return True
    except sqlite3.Error as error:
        print (f"DEU UM ERRO AQUI:{error}")
        return False