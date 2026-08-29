import sqlite3 as conector

try:
    # 1. Crear la base agenda.db y la tabla Contato
    conexao = conector.connect("./agenda.db")
    cursor = conexao.cursor()

    comando = """CREATE TABLE IF NOT EXISTS Contato (
        id INTEGER NOT NULL,
        nome TEXT NOT NULL,
        telefone INTEGER NOT NULL,
        email TEXT NOT NULL,
        PRIMARY KEY (id)
    );"""
    cursor.execute(comando)

    # 2. Insertar tres contactos usando ? como parámetro
    valores = [
        (1, "Luis", 45454545, "luis@aaa.com"),
        (2, "Nicolas", 54545454, "nicolas@aaa.com"),
        (3, "Filipe", 455445, "filipe@aaa.com"),
    ]
    sql_insert = """INSERT OR IGNORE INTO Contato (id, nome, telefone, email)
                    VALUES (?, ?, ?, ?)"""
    cursor.executemany(sql_insert, valores)
    conexao.commit()

    # 3. Listar todos los contactos con SELECT y fetchall()
    print("--- PASO 3: LISTA INICIAL DE CONTACTOS ---")
    sql_select = "SELECT id, nome, telefone, email FROM Contato"
    cursor.execute(sql_select)
    contactos = cursor.fetchall()

    for c in contactos:
        print(f"ID: {c[0]} | Nome: {c[1]} | Tel: {c[2]} | Email: {c[3]}")

    # 4. Actualizar el teléfono de un contacto por ID
    nuevo_telefono = 99998888
    id_actualizar = 1
    sql_update = "UPDATE Contato SET telefone = ? WHERE id = ?"
    cursor.execute(sql_update, (nuevo_telefono, id_actualizar))
    conexao.commit()

    # 5. Remover un contacto y listar nuevamente para comprobar
    id_eliminar = 3
    sql_delete = "DELETE FROM Contato WHERE id = ?"
    cursor.execute(sql_delete, (id_eliminar,))
    conexao.commit()

    print("\n--- PASO 5: LISTA TRAS ACTUALIZAR Y ELIMINAR ---")
    cursor.execute(sql_select)
    contactos_finales = cursor.fetchall()

    for c in contactos_finales:
        print(f"ID: {c[0]} | Nome: {c[1]} | Tel: {c[2]} | Email: {c[3]}")

except conector.DatabaseError as err:
    print("Erro no banco de dados", err)

finally:
    if "conexao" in locals():
        conexao.close()