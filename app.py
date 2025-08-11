from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return '''
        <html>
        <body>
            <form action="/greet" method="POST">
                Enter your name: <input type="text" name="username">
                <input type="submit" value="Submit">
            </form>
        </body>
        </html>
    '''

@app.route('/greet', methods=['POST'])
def greet():
    user_input = request.form['username']
    return f"Hello {user_input}, Welcome to this app for Docker demonstration."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


#     Install Docker Desktop  
# Sign in to Dockerhub and Docker Desktop  

# Docker Desktop:  
# > Check docker install: cli -> "docker"  
# > Pull the hello-world image and run it  

# Build docker image: docker build -t mlops-docker-demo .  
# Run the container: docker run -p 5000:5000 mlops-docker-demo  
# Tag your image: docker tag mlops-docker-demo swapnilmishra123/mlops-docker-demo:latest1  
# Assure that you're logged in: docker login  
# Push image to dockerhub: docker push swapnilmishra123/mlops-docker-demo:latest1  
# Pull image from dockerhub: docker pull swapnilmishra123/mlops-docker-demo:latest1  
# Run the Pulled image: docker run -p 5000:5000 swapnilmishra123/mlops-docker-demo:latest1  
