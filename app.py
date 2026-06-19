from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

with open("data/admission.json", "r", encoding="utf-8") as f:
    chatbot = json.load(f)

courses = {

    "BCA": {
        "fee": "₹65,000 per year",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "Passed 12th with minimum 50%.",
    },

    "BBA": {
        "fee": "₹70,000 per year",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "Passed 12th with minimum 50%.",
    },

    "B.Com": {
        "fee": "₹60,000 per year",
        "duration": "3 Years (6 Semesters)",
        "eligibility": "Passed 12th with minimum 45%.",
    }

}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    choice = request.json["choice"]


    if choice == "Main Menu":
        return jsonify(chatbot["main"])


    if choice in chatbot:
        return jsonify(chatbot[choice])


    if choice in courses:

        return jsonify({

            "message": f" 📚 {choice}\n\nChoose an option.",

            "options": [

                f"{choice} Eligibility",
                f"{choice} Fee",
                f"{choice} Duration",
                f"{choice} Admission Steps",
                "Admission Process"

            ]

        })


    for course in courses:

        if choice == f"{course} Eligibility":

            return jsonify({

                "message": f"Eligibility\n\n{courses[course]['eligibility']}",

                "options": [

                    f"{course} Fee",
                    f"{course} Duration",
                    f"{course} Admission Steps",
                    "Admission Process"

                ]

            })


        if choice == f"{course} Fee":

            return jsonify({

                "message": f"Fee Structure\n\n{courses[course]['fee']}",

                "options": [

                    f"{course} Eligibility",
                    f"{course} Duration",
                    f"{course} Admission Steps",
                    "Admission Process"

                ]

            })


        if choice == f"{course} Duration":

            return jsonify({

                "message": f"Duration\n\n{courses[course]['duration']}",

                "options": [

                    f"{course} Fee",
                    f"{course} Eligibility",
                    f"{course} Admission Steps",
                    "Admission Process"

                ]

            })


        if choice == f"{course} Admission Steps":

            return jsonify({

                "message":
                "Admission Steps\n\n"
                "1️⃣ Fill Application Form\n"
                "2️⃣ Upload Documents\n"
                "3️⃣ Pay Registration Fee\n"
                "4️⃣ Verification\n"
                "5️⃣ Admission Confirmed",

                "options":[

                    "Documents Required",
                    "Contact Office",
                    "Main Menu"

                ]

            })

    return jsonify({

        "message":"Sorry, I didn't understand that.",

        "options":[

            "Main Menu"

        ]

    })


if __name__ == "__main__":
    app.run(debug=True)