from flask import Flask ,render_template 
import requests
import os


app = Flask(__name__)

PORT = os.environ.get('PORT', 9000)

BACKEND_URL = os.environ.get('BACKEND_URL', 'http://localhost:8000')

@app.route('/')
def index():

    #get from api

    response = requests.get(f'{BACKEND_URL}/api/get')
    
    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

 
    data = response.json()

    print(data, type(data))

    

    env = dict(os.environ)

    

    return render_template('index.html', env = env, data = data['data'])

#@app.route('/test')
#def test():
 
    #response = requests.get(f'{BACKEND_URL}/api/get')
 
    #data = response.json()

    #print(data, type(data))

    #return data 



if __name__ == '__main__':

    app.run(debug=True,port=PORT, host='0.0.0.0')    