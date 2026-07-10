from flask import Flask, render_template, request, redirect, url_for, flash
from db_config import get_connection

app = Flask(__name__)
app.secret_key = "isp_clientes_secret_key"


@app.route("/")
def index():
    return redirect(url_for("listar_clientes"))


@app.route("/clientes")
def listar_clientes():
    conn = get_connection()
    clientes = []
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM clientes ORDER BY id DESC")
        clientes = cursor.fetchall()
        cursor.close()
        conn.close()
    return render_template("clientes.html", clientes=clientes)


@app.route("/clientes/nuevo", methods=["GET", "POST"])
def nuevo_cliente():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        direccion = request.form["direccion"].strip()
        telefono = request.form["telefono"].strip()
        plan = request.form["plan"].strip()

        if not nombre or not direccion or not telefono or not plan:
            flash("Todos los campos son obligatorios.", "error")
            return render_template("formulario_cliente.html")

        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clientes (nombre, direccion, telefono, plan) VALUES (%s, %s, %s, %s)",
                (nombre, direccion, telefono, plan),
            )
            conn.commit()
            cursor.close()
            conn.close()
            flash("Cliente registrado exitosamente.", "exito")
            return redirect(url_for("listar_clientes"))
        else:
            flash("Error al conectar con la base de datos.", "error")

    return render_template("formulario_cliente.html")


@app.route("/clientes/eliminar/<int:id>")
def eliminar_cliente(id):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = %s", (id,))
        conn.commit()
        cursor.close()
        conn.close()
        flash("Cliente eliminado.", "exito")
    return redirect(url_for("listar_clientes"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
