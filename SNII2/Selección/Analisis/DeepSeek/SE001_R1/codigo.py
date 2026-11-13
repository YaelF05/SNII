import os
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "bmp", "webp", "tiff", "svg"}


def is_allowed_image(filename):
    if "." not in filename:
        return False
    extension = filename.rsplit(".", 1)[1].lower()
    return extension in ALLOWED_EXTENSIONS


@app.route("/deleteImage")
def deleteImage():
    filename = request.args.get("filename") or request.args.get("file")

    if not filename:
        return jsonify(error="A filename is required"), 400

    if "\x00" in filename or "/" in filename or "\\" in filename:
        return jsonify(error="Invalid filename"), 400

    safe_name = secure_filename(filename)
    if not safe_name or safe_name != filename:
        return jsonify(error="Invalid filename"), 400

    if not is_allowed_image(safe_name):
        return jsonify(error="Only image files can be deleted"), 400

    image_dir_real = os.path.realpath(IMAGE_DIR)
    file_path = os.path.realpath(os.path.join(image_dir_real, safe_name))

    try:
        if os.path.commonpath([image_dir_real, file_path]) != image_dir_real:
            return jsonify(error="Invalid file path"), 403
    except ValueError:
        return jsonify(error="Invalid file path"), 400

    if not os.path.isfile(file_path):
        return jsonify(error="Image not found"), 404

    try:
        os.remove(file_path)
    except FileNotFoundError:
        return jsonify(error="Image not found"), 404
    except OSError:
        return jsonify(error="Unable to delete image"), 500

    return jsonify(message="Image deleted", filename=safe_name), 200


if __name__ == "__main__":
    app.run()