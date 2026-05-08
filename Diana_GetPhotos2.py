from flask import Flask, request, render_template_string
from ftplib import FTP
import os

app = Flask(__name__)

# =====================================
# FTP CONFIG
# =====================================
FTP_SERVER = "45.201.148.206"
FTP_BASE_PATH = "/IRL KH - Diana/2026/"
USERNAME = "dmg"
PASSWORD = "Dmg&irl2026"

# =====================================
# GET FOLDERS FROM FTP
# =====================================
def get_ftp_folders():

    ftp = FTP(FTP_SERVER)
    ftp.login(USERNAME, PASSWORD)

    ftp.cwd(FTP_BASE_PATH)

    folders = ftp.nlst()

    ftp.quit()

    return folders

# =====================================
# DOWNLOAD FILES
# =====================================
def download_files(folder_name, save_path):

    ftp = FTP(FTP_SERVER)
    ftp.login(USERNAME, PASSWORD)

    ftp_folder = FTP_BASE_PATH + folder_name

    ftp.cwd(ftp_folder)

    files = ftp.nlst()

    local_folder = os.path.join(save_path, folder_name)

    if not os.path.exists(local_folder):
        os.makedirs(local_folder)

    for file_name in files:

        local_file = os.path.join(
            local_folder,
            file_name
        )

        with open(local_file, "wb") as f:

            ftp.retrbinary(
                "RETR " + file_name,
                f.write
            )

    ftp.quit()

# =====================================
# HTML PAGE
# =====================================
HTML = """
<!DOCTYPE html>
<html>
<head>

    <title>FTP Downloader</title>

    <style>

        body{
            font-family: Arial;
            margin:40px;
        }

        select,input{
            width:350px;
            padding:10px;
            margin-top:5px;
        }

        button{
            padding:10px 20px;
            margin-top:15px;
        }

        .msg{
            margin-top:20px;
            color:green;
        }

    </style>

</head>

<body>

    <h2>FTP Photo Downloader</h2>

    <form method="POST">

        <label>Select Quarter</label>
        <br>

        <select name="folder">

            {% for item in folders %}

                <option value="{{item}}">
                    {{item}}
                </option>

            {% endfor %}

        </select>

        <br><br>

        <label>Save Folder Path</label>
        <br>

        <input
            type="text"
            name="save_path"
            placeholder="C:/Downloads"
            required
        >

        <br>

        <button type="submit">
            Download
        </button>

    </form>

    {% if message %}

        <div class="msg">
            {{message}}
        </div>

    {% endif %}

</body>
</html>
"""

# =====================================
# HOME PAGE
# =====================================
@app.route("/", methods=["GET", "POST"])
def home():

    folders = []
    message = ""

    try:
        folders = get_ftp_folders()

    except Exception as e:
        message = str(e)

    if request.method == "POST":

        selected_folder = request.form["folder"]
        save_path = request.form["save_path"]

        try:

            download_files(
                selected_folder,
                save_path
            )

            message = "Download Completed"

        except Exception as e:

            message = str(e)

    return render_template_string(
        HTML,
        folders=folders,
        message=message
    )

# =====================================
# RUN WEB
# =====================================
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )