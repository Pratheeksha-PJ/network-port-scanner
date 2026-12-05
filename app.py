
from flask import Flask, render_template, request, send_from_directory, abort
from Scanner import scan_ports

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    scan_data = None
    error = None

    if request.method == "POST":
        target = request.form.get("target", "")
        ports = request.form.get("ports", "")

        try:
            scan_data = scan_ports(target, ports)
        except ValueError as e:
            error = str(e)

    return render_template(
        "index.html",
        scan_data=scan_data,
        error=error
    )


# DOWNLOAD REPORT ROUTE
@app.route("/download/<filename>")
def download_report(filename):
    if not filename.startswith("scan_results_"):
        abort(404)

    if not filename.endswith((".csv", ".json")):
        abort(404)

    return send_from_directory(
        app.root_path,
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
