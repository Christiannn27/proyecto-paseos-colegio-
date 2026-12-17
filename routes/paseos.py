from flask import Blueprint, render_template, request, redirect, url_for
from db import get_db_connection

paseos_bp = Blueprint('paseos', __name__, url_prefix='/paseos')


@paseos_bp.route('/', methods=['GET', 'POST'])
def listar_y_crear():
    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        estudiante_id = request.form['estudiante_id']
        accion = request.form['accion']
        detalle = request.form['detalle']

        cur.execute(
            'INSERT INTO bitacora_paseo (estudiante_id, accion, detalle) VALUES (%s, %s, %s);',
            (estudiante_id, accion, detalle)
        )
        conn.commit()

        cur.close()
        conn.close()
        return redirect(url_for('paseos.listar_y_crear'))

    cur.execute('''
        SELECT b.id, b.estudiante_id, e.nombre, b.accion, b.detalle, b.fecha_registro
        FROM bitacora_paseo b
        LEFT JOIN estudiantes e ON b.estudiante_id = e.id
        ORDER BY b.id ASC;
    ''')
    paseos = cur.fetchall()

    cur.execute('SELECT id, nombre FROM estudiantes ORDER BY nombre ASC;')
    estudiantes = cur.fetchall()

    cur.close()
    conn.close()
    return render_template('paseos.html', paseos=paseos, estudiantes=estudiantes, editar=None)


@paseos_bp.route('/editar/<int:id>')
def editar_form(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        'SELECT id, estudiante_id, accion, detalle, fecha_registro FROM bitacora_paseo WHERE id = %s;',
        (id,)
    )
    paseo_editar = cur.fetchone()

    cur.execute('''
        SELECT b.id, b.estudiante_id, e.nombre, b.accion, b.detalle, b.fecha_registro
        FROM bitacora_paseo b
        LEFT JOIN estudiantes e ON b.estudiante_id = e.id
        ORDER BY b.id ASC;
    ''')
    paseos = cur.fetchall()

    cur.execute('SELECT id, nombre FROM estudiantes ORDER BY nombre ASC;')
    estudiantes = cur.fetchall()

    cur.close()
    conn.close()
    return render_template('paseos.html', paseos=paseos, estudiantes=estudiantes, editar=paseo_editar)


@paseos_bp.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    estudiante_id = request.form['estudiante_id']
    accion = request.form['accion']
    detalle = request.form['detalle']

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        'UPDATE bitacora_paseo SET estudiante_id = %s, accion = %s, detalle = %s WHERE id = %s;',
        (estudiante_id, accion, detalle, id)
    )
    conn.commit()

    cur.close()
    conn.close()
    return redirect(url_for('paseos.listar_y_crear'))


@paseos_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('DELETE FROM bitacora_paseo WHERE id = %s;', (id,))
    conn.commit()

    cur.close()
    conn.close()
    return redirect(url_for('paseos.listar_y_crear'))