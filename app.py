from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

# Home route with improved design and animation
@app.route("/")
def home():
    html_content = """
    <html>
        <head>
            <style>
                body {
                    background-color: #fce4ec;
                    color: #e91e63;
                    font-family: 'Arial', sans-serif;
                    margin: 0;
                    padding: 0;
                    text-align: center;
                }
                h1 {
                    font-size: 3em;
                    margin-top: 20px;
                    animation: fadeIn 2s ease-in-out;
                }
                p {
                    font-size: 1.2em;
                    margin: 20px 0;
                }
                nav a {
                    text-decoration: none;
                    color: #e91e63;
                    font-weight: bold;
                    margin: 0 15px;
                    transition: color 0.3s ease;
                }
                nav a:hover {
                    color: #880e4f;
                }
                @keyframes fadeIn {
                    from {
                        opacity: 0;
                    }
                    to {
                        opacity: 1;
                    }
                }
            </style>
        </head>
        <body>
            <h1>Welcome to EduPlatform</h1>
            <p>Your gateway to secure and modern education.</p>
            <nav>
                <a href="/courses">Courses</a> | 
                <a href="/about">About Us</a>
            </nav>
        </body>
    </html>
    """
    return render_template_string(html_content)

# Courses route with animations
@app.route("/courses")
def courses():
    html_content = """
    <html>
        <head>
            <style>
                body {
                    background-color: #fce4ec;
                    color: #e91e63;
                    font-family: 'Arial', sans-serif;
                    margin: 0;
                    padding: 0;
                    text-align: center;
                }
                h1 {
                    font-size: 2.5em;
                    margin-top: 20px;
                    animation: slideIn 1.5s ease-in-out;
                }
                ul {
                    list-style-type: none;
                    padding: 0;
                }
                li {
                    font-size: 1.2em;
                    margin: 10px 0;
                    animation: fadeIn 2s ease-in-out;
                }
                a {
                    text-decoration: none;
                    color: #e91e63;
                    font-weight: bold;
                    transition: color 0.3s ease;
                }
                a:hover {
                    color: #880e4f;
                }
                @keyframes slideIn {
                    from {
                        transform: translateY(-50px);
                        opacity: 0;
                    }
                    to {
                        transform: translateY(0);
                        opacity: 1;
                    }
                }
                @keyframes fadeIn {
                    from {
                        opacity: 0;
                    }
                    to {
                        opacity: 1;
                    }
                }
            </style>
        </head>
        <body>
            <h1>Our Courses</h1>
            <ul>
                <li>Introduction to DevSecOps</li>
                <li>Secure Coding Practices</li>
                <li>CI/CD Pipeline Fundamentals</li>
            </ul>
            <a href="/">Back to Home</a>
        </body>
    </html>
    """
    return render_template_string(html_content)

# About route with animations
@app.route("/about")
def about():
    html_content = """
    <html>
        <head>
            <style>
                body {
                    background-color: #fce4ec;
                    color: #e91e63;
                    font-family: 'Arial', sans-serif;
                    margin: 0;
                    padding: 0;
                    text-align: center;
                }
                h1 {
                    font-size: 2.5em;
                    margin-top: 20px;
                    animation: fadeIn 2s ease-in-out;
                }
                p {
                    font-size: 1.2em;
                    margin: 20px 0;
                }
                a {
                    text-decoration: none;
                    color: #e91e63;
                    font-weight: bold;
                    transition: color 0.3s ease;
                }
                a:hover {
                    color: #880e4f;
                }
                @keyframes fadeIn {
                    from {
                        opacity: 0;
                    }
                    to {
                        opacity: 1;
                    }
                }
            </style>
        </head>
        <body>
            <h1>About EduPlatform</h1>
            <p>EduPlatform is dedicated to providing secure and modern education for developers.</p>
            <a href="/">Back to Home</a>
        </body>
    </html>
    """
    return render_template_string(html_content)

# Health check endpoint
@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

# Info endpoint for metadata
@app.route("/info")
def info():
    return jsonify({
        "app_name": "EduPlatform",
        "version": "1.0.0",
        "author": "Your Name"
    }), 200

# Custom error handler for 404
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not Found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)