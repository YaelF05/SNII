import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    file_name = request.args.get('fileName')
    
    if not file_name:
        return jsonify({'error': 'No file name provided'}), 400
    
    file_path = os.path.join('/private/tmp', file_name)
    
    if not os.path.exists(file_path):
        return jsonify({'error': 'File does not exist'}), 404
    
    if not file_name.endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp')):
        return jsonify({'error': 'Invalid file type'}), 400
    
    try:
        os.remove(file_path)
        return jsonify({'message': 'File deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)