from flask import Flask, request, send_file, jsonify, send_from_directory, render_template
from rembg import remove
import io
import os

APP_ROOT = os.path.dirname(os.path.abspath(__file__))

# Tell Flask to use the current folder for both static and templates
app = Flask(__name__, static_folder=APP_ROOT, template_folder=APP_ROOT)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    # Serve any file (css, js, images, etc.) from the same folder
    return send_from_directory(APP_ROOT, filename)

@app.route('/remove-background', methods=['POST'])
def remove_background():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image file selected'}), 400

        input_image = file.read()
        output_image = remove(input_image)
        img_io = io.BytesIO(output_image)
        img_io.seek(0)

        return send_file(
            img_io,
            mimetype='image/png',
            as_attachment=False,
            download_name='background_removed.png'
        )

    except Exception as e:
        print(f"Error processing image: {str(e)}")
        return jsonify({'error': 'Failed to process image'}), 500

@app.errorhandler(413)
def too_large(e):
    return jsonify({'error': 'File too large. Maximum size is 16MB.'}), 413

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
