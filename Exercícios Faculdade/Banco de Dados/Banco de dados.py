import sqlite3

# 1. Conectar ao banco de dados
# (Se o arquivo 'meubanco.db' não existir, ele será criado)
try:
    conn = sqlite3.connect('meubanco.db')
    cursor = conn.cursor()
    print("Banco de dados conectado com sucesso!")

    # 2. Criar uma tabela (se ela não existir)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    ''')
    print("Tabela 'usuarios' verificada/criada.")

    # 3. Inserir dados
    # Usamos 'OR IGNORE' para não dar erro se o email (que é UNIQUE) já existir
    cursor.execute("INSERT OR IGNORE INTO usuarios (nome, email) VALUES (?, ?)", ('Alice', 'alice@exemplo.com'))
    cursor.execute("INSERT OR IGNORE INTO usuarios (nome, email) VALUES (?, ?)", ('Bruno', 'bruno@exemplo.com'))

    # 4. Salvar (comitar) as mudanças
    conn.commit()
    print("Dados inseridos.")

    # 5. Consultar (SELECT) os dados
    print("\n--- Usuários no Banco ---")
    cursor.execute("SELECT * FROM usuarios")
    
    # fetchall() busca todos os resultados
    resultados = cursor.fetchall()
    
    for linha in resultados:
        print(f"ID: {linha[0]}, Nome: {linha[1]}, Email: {linha[2]}")

except sqlite3.Error as e:
    print(f"Ocorreu um erro ao conectar ou operar o SQLite: {e}")

finally:
    # 6. Fechar a conexão
    if conn:
        conn.close()
        print("\nConexão fechada.")