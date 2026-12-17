from flask import Blueprint, render_template, request, redirect, url_for
from db import get_db_connection

no_asisten_bp = Blueprint('no_asisten', __name__, url_prefix='/no-asisten')


@no_asisten_bp.route('/', methods=['GET', 'POST'])
def listar_y_crear():
    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        estudiante_id = request.form['estudiante_id']
        motivo = request.form['motivo']
        observacion = request.form['observacion']

        cur.execute(
            'INSERT INTO no_asisten_paseo (estudiante_id, motivo, observacion) VALUES (%s, %s, %s);',
            (estudiante_id, motivo, observacion)
        )
        conn.commit()

        cur.close()
        conn.close()
        return redirect(url_for('no_asisten.listar_y_crear'))

    cur.execute('''
        SELECT n.id, n.estudiante_id, e.nombre, e.grado, n.motivo, n.observacion, n.fecha_registro
        FROM no_asisten_paseo n
        LEFT JOIN estudiantes e ON n.estudiante_id = e.id
        ORDER BY n.id ASC;
    ''')
    no_asisten = cur.fetchall()

    cur.execute('SELECT id, nombre, grado FROM estudiantes ORDER BY nombre ASC;')
    estudiantes = cur.fetchall()

    cur.close()
    conn.close()
    return render_template('no_asisten.html', no_asisten=no_asisten, estudiantes=estudiantes, editar=None)


@no_asisten_bp.route('/editar/<int:id>')
def editar_form(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        'SELECT id, estudiante_id, motivo, observacion, fecha_registro FROM no_asisten_paseo WHERE id = %s;',
        (id,)
    )
    registro_editar = cur.fetchone()

    cur.execute('''
        SELECT n.id, n.estudiante_id, e.nombre, e.grado, n.motivo, n.observacion, n.fecha_registro
        FROM no_asisten_paseo n
        LEFT JOIN estudiantes e ON n.estudiante_id = e.id
        ORDER BY n.id ASC;
    ''')
    no_asisten = cur.fetchall()

    cur.execute('SELECT id, nombre, grado FROM estudiantes ORDER BY nombre ASC;')
    estudiantes = cur.fetchall()

    cur.close()
    conn.close()
    return render_template('no_asisten.html', no_asisten=no_asisten, estudiantes=estudiantes, editar=registro_editar)


@no_asisten_bp.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    estudiante_id = request.form['estudiante_id']
    motivo = request.form['motivo']
    observacion = request.form['observacion']

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        'UPDATE no_asisten_paseo SET estudiante_id = %s, motivo = %s, observacion = %s WHERE id = %s;',
        (estudiante_id, motivo, observacion, id)
    )
    conn.commit()

    cur.close()
    conn.close()
    return redirect(url_for('no_asisten.listar_y_crear'))


@no_asisten_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('DELETE FROM no_asisten_paseo WHERE id = %s;', (id,))
    conn.commit()

    cur.close()
    conn.close()
    return redirect(url_for('no_asisten.listar_y_crear'))