from flask import Flask, render_template, request, redirect, flash
import sqlite3


app = Flask(__name__)

app.secret_key = "nishad123"


# Create database and table
def create_table():

    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        email TEXT
    )
    """)

    conn.commit()
    conn.close()



create_table()



# Home page + Add contact + Search
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        phone = request.form["phone"]
        email = request.form["email"]


        conn = sqlite3.connect("contacts.db")
        cursor = conn.cursor()


        cursor.execute(
            "INSERT INTO contacts(name, phone, email) VALUES(?,?,?)",
            (name, phone, email)
        )


        conn.commit()
        conn.close()


        flash("Contact added successfully!")

        return redirect("/")



    search = request.args.get("search")


    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()



    if search:

        cursor.execute(
            "SELECT * FROM contacts WHERE name LIKE ?",
            ('%' + search + '%',)
        )

    else:

        cursor.execute(
            "SELECT * FROM contacts"
        )



    contacts = cursor.fetchall()



    cursor.execute(
        "SELECT COUNT(*) FROM contacts"
    )

    total_contacts = cursor.fetchone()[0]


    conn.close()



    return render_template(
        "index.html",
        contacts=contacts,
        total_contacts=total_contacts,
        search=search if search else ""
    )





# Delete contact
@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()


    cursor.execute(
        "DELETE FROM contacts WHERE id=?",
        (id,)
    )


    conn.commit()
    conn.close()


    flash("Contact deleted successfully!")


    return redirect("/")





# Edit contact
@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit(id):


    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()



    if request.method == "POST":


        name = request.form["name"]
        phone = request.form["phone"]
        email = request.form["email"]



        cursor.execute(
            """
            UPDATE contacts
            SET name=?, phone=?, email=?
            WHERE id=?
            """,
            (name, phone, email, id)
        )


        conn.commit()
        conn.close()


        flash("Contact updated successfully!")


        return redirect("/")




    cursor.execute(
        "SELECT * FROM contacts WHERE id=?",
        (id,)
    )


    contact = cursor.fetchone()


    conn.close()


    return render_template(
        "edit.html",
        contact=contact
    )






# Important for Docker
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )