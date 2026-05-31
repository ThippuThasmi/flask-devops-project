from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>DevOps CI/CD Project</title>
        <style>
            body {
                background-color: #1e1e2f;
                color: white;
                text-align: center;
                font-family: Arial, sans-serif;
                margin-top: 100px;
            }

            h1 {
                color: #00ffcc;
                font-size: 50px;
            }

            p {
                font-size: 28px;
                color: #f5f5f5;
            }

            .box {
                background-color: #2c2c54;
                padding: 40px;
                border-radius: 15px;
                width: 60%;
                margin: auto;
                box-shadow: 0px 0px 20px rgba(0,255,204,0.5);
            }
        </style>
    </head>

    <body>
        <div class="box">
            <h1>🚀 DevOps CI/CD Project</h1>
            <p>Welcome to my DevOps Project</p>
        </div>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return """
    <html>
    <body style="background-color:White; color:lime; text-align:center; margin-top:100px;">
        <h1 style="font-size:50px;">✅ Application is Healthy</h1>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )