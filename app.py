from flask import Flask
from config import SECRET_KEY, DEBUG_MODE
from routes.home import home_bp
from routes.estudiantes import estudiantes_bp
from routes.paseos import paseos_bp
from routes.no_asisten import no_asisten_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY

app.register_blueprint(home_bp)
app.register_blueprint(estudiantes_bp)
app.register_blueprint(paseos_bp)
app.register_blueprint(no_asisten_bp)

if __name__ == '__main__':
    app.run(debug=DEBUG_MODE)