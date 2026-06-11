import os
from flask import Flask, render_template, request, jsonify
from flask_mail import Mail, Message
from werkzeug.utils import secure_filename

app = Flask(__name__)

# ── Uploads ──
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'webp'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

# ── Correo ── (cambia estos datos)
app.config['MAIL_SERVER']         = 'smtp.gmail.com'
app.config['MAIL_PORT']           = 587
app.config['MAIL_USE_TLS']        = True
app.config['MAIL_USERNAME']       = 'tu_correo@gmail.com'
app.config['MAIL_PASSWORD']       = 'tu_contraseña_de_app'
app.config['MAIL_DEFAULT_SENDER'] = 'tu_correo@gmail.com'

CORREO_DESTINO = 'info@elume.co'
mail = Mail(app)

def extension_permitida(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/enviar-casting', methods=['POST'])
def enviar_casting():
    try:
        nombre    = request.form.get('nombre', '').strip()
        apellido  = request.form.get('apellido', '').strip()
        email     = request.form.get('email', '').strip()
        telefono  = request.form.get('telefono', '').strip()
        edad      = request.form.get('edad', '').strip()
        altura    = request.form.get('altura', '').strip()
        ciudad    = request.form.get('ciudad', '').strip()
        categoria = request.form.get('categoria', '').strip()
        mensaje   = request.form.get('mensaje', '').strip()

        if not nombre or not email:
            return jsonify({'ok': False, 'error': 'Nombre y correo son obligatorios'}), 400

        fotos_guardadas = []
        for foto in request.files.getlist('fotos'):
            if foto and extension_permitida(foto.filename):
                filename = secure_filename(f"{nombre}_{apellido}_{foto.filename}")
                foto.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                fotos_guardadas.append(filename)

        msg = Message(
            subject=f'Nueva aplicación de casting — {nombre} {apellido}',
            recipients=[CORREO_DESTINO]
        )
        msg.body = f"""
Nueva aplicación de casting recibida — ÉLUME

Nombre:    {nombre} {apellido}
Correo:    {email}
Teléfono:  {telefono}
Edad:      {edad} años
Altura:    {altura} cm
Ciudad:    {ciudad}
Categoría: {categoria}

Mensaje:
{mensaje}

Fotos: {', '.join(fotos_guardadas) if fotos_guardadas else 'Sin fotos'}
"""
        mail.send(msg)
        return jsonify({'ok': True})

    except Exception as e:
        print(f'Error: {e}')
        return jsonify({'ok': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
