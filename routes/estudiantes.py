from flask import Blueprint, render_template, request, redirect, url_for
from db import get_db_connection

estudiantes_bp = Blueprint('estudiantes', __name__, url_prefix='/estudiantes')


@estudiantes_bp.route('/', methods=['GET', 'POST'])
def listar_y_crear():
    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = request.form['edad']
        grado = request.form['grado']

        cur.execute(
            'INSERT INTO estudiantes (nombre, edad, grado) VALUES (%s, %s, %s);',
            (nombre, edad, grado)
        )
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('estudiantes.listar_y_crear'))

    cur.execute('SELECT id, nombre, edad, grado FROM estudiantes ORDER BY id ASC;')
    estudiantes = cur.fetchall()

    cur.close()
    conn.close()
    return render_template('estudiantes.html', estudiantes=estudiantes, editar=None)


@estudiantes_bp.route('/editar/<int:id>')
def editar_form(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('SELECT id, nombre, edad, grado FROM estudiantes WHERE id = %s;', (id,))
    estudiante_editar = cur.fetchone()

    cur.execute('SELECT id, nombre, edad, grado FROM estudiantes ORDER BY id ASC;')
    estudiantes = cur.fetchall()

    cur.close()
    conn.close()
    return render_template('estudiantes.html', estudiantes=estudiantes, editar=estudiante_editar)


@estudiantes_bp.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    nombre = request.form['nombre']
    edad = request.form['edad']
    grado = request.form['grado']

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        'UPDATE estudiantes SET nombre = %s, edad = %s, grado = %s WHERE id = %s;',
        (nombre, edad, grado, id)
    )
    conn.commit()

    cur.close()
    conn.close()
    return redirect(url_for('estudiantes.listar_y_crear'))


@estudiantes_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('DELETE FROM estudiantes WHERE id = %s;', (id,))
    conn.commit()

    cur.close()
    conn.close()
    return redirect(url_for('estudiantes.listar_y_crear'))