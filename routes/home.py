from flask import Blueprint, render_template
from db import get_db_connection

home_bp = Blueprint('home', __name__)


@home_bp.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('SELECT COUNT(*) FROM estudiantes;')
    total_estudiantes = cur.fetchone()[0]

    cur.execute('SELECT COUNT(*) FROM bitacora_paseo;')
    total_paseos = cur.fetchone()[0]

    cur.execute('SELECT COUNT(*) FROM no_asisten_paseo;')
    total_no_asisten = cur.fetchone()[0]

    cur.close()
    conn.close()

    return render_template(
        'index.html',
        title='Paseos Escolares',
        total_estudiantes=total_estudiantes,
        total_paseos=total_paseos,
        total_no_asisten=total_no_asisten
    )