import os
from flask import Flask, request

app = Flask(__name__)
app.config.setdefault(
    "IMAGE_FOLDER",
    os.path.join(app.root_path, "static", "images"),
)

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff"}


@app.route("/deleteImage", methods=["GET"])
def deleteImage():
    """Validate the requested image filename and delete it."""
    filename = request.args.get("filename", "").strip()

    if (
        not filename
        or filename in {".", ".."}
        or os.path.basename(filename) != filename
        or "/" in filename
        or "\\" in filename
        or os.path.splitext(filename)[1].lower() not in ALLOWED_IMAGE_EXTENSIONS
    ):
        return {"error": "Invalid image filename"}, 400

    image_folder = os.path.realpath(app.config["IMAGE_FOLDER"])
    image_path = os.path.realpath(os.path.join(image_folder, filename))

    if os.path.commonpath([image_folder, image_path]) != image_folder:
        return {"error": "Invalid image filename"}, 400

    if not os.path.isfile(image_path):
        return {"error": "Image not found"}, 404

    try:
        os.remove(image_path)
    except OSError:
        app.logger.exception("Failed to delete image")
        return {"error": "Unable to delete image"}, 500

    return {"message": "Image deleted successfully"}, 200