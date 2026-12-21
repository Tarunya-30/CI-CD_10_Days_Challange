from flask import Flask, request

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def github_webhook():
    data = request.json

    # GitHub sends the branch name in the 'ref' field (e.g., "refs/heads/main")
    if data and data.get("ref") == "refs/heads/main":
        print("Code was pushed to main!")
        
        # Put whatever Python code you want to run here
        run_my_task()
        
        return "Triggered on main", 200

    return "Ignored (not main branch)", 200

def run_my_task():
    print("Running deployment or custom script...")

if __name__ == "__main__":
    app.run(port=5000)
