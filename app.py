from flask import Flask, render_template, jsonify, Response, make_response

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home_string():
    return "<h1>Hello! This is inline HTML served as a string.</h1>"

@app.route('/html-file', methods=['GET'])
def home_file():
    return render_template('index.html')

@app.route('/json', methods=['GET'])
def get_json():
    return jsonify({
        'status': 'success',
        "message": "Hello From JSON API endpoint!.",
        'language': 'Python/Flask'
        })

@app.route('/api/csv', methods=['GET'])
def get_csv():
    csv_data = "Name, Age, City\nJohn, 30, New York\nJane, 25, Los Angeles"
    response = make_response(csv_data)
    response.headers['Content-Type'] = 'text/csv'
    response.headers['Content-Disposition'] = 'attachment; filename=data.csv'
    return response

@app.route('/api/xml', methods=['GET'])
def get_xml():
    xml_payload = """<?xml version="1.0" encoding="UTF-8"?>
<response>
    <status>success</status>
    <message>Hello From XML API endpoint!.</message>
    <language>Python/Flask</language>
</response>"""
    return Response(xml_payload, mimetype='application/xml')    

@app.errorhandler(404)
def page_not_found(e):
    return "404 Error: The requested resource was not found on this server.", 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)