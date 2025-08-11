from flask import Flask, request, render_template, send_file
import pdfkit
import os

app = Flask(__name__)

# ✅ Set the correct path to wkhtmltopdf.exe
path_to_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_to_wkhtmltopdf)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_to_pdf():
    url = request.form.get('url')
    
    try:
        pdf_path = 'website.pdf'
        # ✅ Pass the config here
        pdfkit.from_url(url, pdf_path, configuration=config)
        return send_file(pdf_path, as_attachment=True)

    except Exception as e:
        return f"Error generating PDF: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)



