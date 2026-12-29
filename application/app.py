from flask import Flask, jsonify


app = Flask(__name__)


@app.route("/")
def home():
  return jsonify({
      "project": : "GitOps Multi-Cluster Deployment",
      "message": "Welcome to our DevOpsproject!",
      "status": "Application is running",
      "environment": "Development"
  })
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


if__name__== "__main__":
   app.run(host-"0.0.0.0", port=5000) 
