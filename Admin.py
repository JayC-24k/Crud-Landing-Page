from auth import conectar, hash_password

def crear_admin_por_defecto():
    conn = conectar()
    cursor = conn.cursor()

    username = "admin"
    email = "admin@gmail.com"
    password = hash_password("ysya.24k")

    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    admin = cursor.fetchone()

    if not admin:
        try:
            cursor.execute("""
                INSERT INTO users (username, email, password, role)
                VALUES (?, ?, ?, ?)
            """, (username, email, password, "admin"))

            conn.commit()
            print(" Admin creado correctamente")
        except Exception as e:
            print(" Error creando admin:", e)
    else:
        print(" El admin ya existe")

    conn.close()

def crear_usuario(username, email, password):
    conn = conectar()
    cursor = conn.cursor()

    try:
        password_hash = hash_password(password)

        cursor.execute("""
            INSERT INTO users (username, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (username, email, password_hash, "user"))

        conn.commit()
        return True
    except Exception as e:
        print(" Error al crear usuario:", e)
        return False
    finally:
        conn.close()


def obtener_usuarios():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, username, email, role, created_at
        FROM users
    """)

    data = cursor.fetchall()
    conn.close()
    return data


def obtener_usuario_por_id(user_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    conn.close()
    return user


def actualizar_usuario(user_id, username=None, email=None, password=None, role=None):
    conn = conectar()
    cursor = conn.cursor()

    campos = []
    valores = []

    if username:
        campos.append("username = ?")
        valores.append(username)

    if email:
        campos.append("email = ?")
        valores.append(email)

    if password:
        campos.append("password = ?")
        valores.append(hash_password(password))

    if role:
        campos.append("role = ?")
        valores.append(role)

    if not campos:
        return False

    valores.append(user_id)

    query = f"UPDATE users SET {', '.join(campos)} WHERE id = ?"

    try:
        cursor.execute(query, valores)
        conn.commit()
        return True
    except Exception as e:
        print(" Error al actualizar usuario:", e)
        return False
    finally:
        conn.close()


def eliminar_usuario(user_id):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        return True
    except Exception as e:
        print(" Error al eliminar usuario:", e)
        return False
    finally:
        conn.close()

def crear_evaluacion(user_id, edad, altura_cm, peso_kg, estrato, actividad, imc, nivel, riesgo):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO evaluations 
            (user_id, edad, altura_cm, peso_kg, estrato, actividad, imc, nivel, riesgo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, edad, altura_cm, peso_kg, estrato, actividad, imc, nivel, riesgo))

        conn.commit()
        return True
    except Exception as e:
        print(" Error al crear evaluación:", e)
        return False
    finally:
        conn.close()


def obtener_evaluaciones(user_id=None):
    conn = conectar()
    cursor = conn.cursor()

    try:
        if user_id:
            cursor.execute("SELECT * FROM evaluations WHERE user_id = ?", (user_id,))
        else:
            cursor.execute("SELECT * FROM evaluations")

        data = cursor.fetchall()
        return data
    except Exception as e:
        print(" Error al obtener evaluaciones:", e)
        return []
    finally:
        conn.close()


def obtener_evaluacion_por_id(eval_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM evaluations WHERE id = ?", (eval_id,))
    data = cursor.fetchone()

    conn.close()
    return data


def actualizar_evaluacion(eval_id, **kwargs):
    conn = conectar()
    cursor = conn.cursor()

    campos = []
    valores = []

    for key, value in kwargs.items():
        campos.append(f"{key} = ?")
        valores.append(value)

    if not campos:
        return False

    valores.append(eval_id)

    query = f"UPDATE evaluations SET {', '.join(campos)} WHERE id = ?"

    try:
        cursor.execute(query, valores)
        conn.commit()
        return True
    except Exception as e:
        print(" Error al actualizar evaluación:", e)
        return False
    finally:
        conn.close()


def eliminar_evaluacion(eval_id):
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM evaluations WHERE id = ?", (eval_id,))
        conn.commit()
        return True
    except Exception as e:
        print(" Error al eliminar evaluación:", e)
        return False
    finally:
        conn.close()