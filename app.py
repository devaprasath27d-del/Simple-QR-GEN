from flask import Flask,request,render_template,url_for
import qrcode as qr
import mysql.connector
from werkzeug.utils import secure_filename
import os
import PIL

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',  # Replace with your MySQL username
        password='1234',  # Replace with your MySQL password
        database='bob',
    )


@app.route('/',methods =['GET','POST'])

def index():
    qr_image = None
    qr_name = None

    if request.method == 'POST':

        web_url = request.form.get('website_url')
        qr_name =request.form.get('web_name')

        if web_url and qr_name:

            safe_name = secure_filename(qr_name) or 'qr_code'
            filename = f'{safe_name}.png'
            image1 = qr.make(web_url)
            img_path = os.path.join('static',filename)             
            image1.save(img_path)
            qr_image = url_for('static',filename = filename)
            conn = get_db_connection()
            cursor = conn.cursor()
            sql = (
                'INSERT INTO qrcode (qr_name,URL,imgpath) VALUES'
                ' (%s, %s, %s)'
            )
            cursor.execute(sql, (qr_name, web_url, filename))
            conn.commit()
            cursor.close()
            conn.close()

    return render_template('index.html',qr_image=qr_image,qr_name =qr_name)

   
if __name__ == "__main__":

    port = int(os.environ.get("PORT",3000))
    app.run(debug = True , host = '0.0.0.0' ,port = port )


