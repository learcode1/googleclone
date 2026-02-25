from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/enviar", methods=["POST"])
def receber_email():
    email = request.form.get("email")
    ip = request.remote_addr  # captura o IP
    print(f"Email recebido: {email} | IP: {ip}")
    return render_template("senha/index.html", email=email)

@app.route("/validar", methods=["POST"])
def receber_senha():
    senha = request.form.get("senha")
    email = request.form.get("email")  # recupera o email escondido no form
    ip = request.remote_addr  # captura o IP
    print(f"Login recebido -> Email: {email} | Senha: {senha} | IP: {ip}")
    return f"<p>Login recebido:<br>Email: {email}<br>Senha: {senha}<br>IP: {ip}</p>"

if __name__ == "__main__":
    app.run(port=8080)
