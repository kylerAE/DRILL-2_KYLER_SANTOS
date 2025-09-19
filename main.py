from js import document

def clear_output():
    out = document.getElementById("output")
    out.innerText = ""  # clears old content

def generate_message(event=None):
    # Get input values
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    clear_output()

    # Multiline string with escape characters
    message = f"""
Student Profile
Name   : \"{name}\"
Age    : {age}\t
School : {school}\\

Notes:
{name} is currently {age} years old and studies at {school}.
This information was gathered through input fields and displayed
using a multiline string in Python via PyScript.
"""
    out = document.getElementById("output")
    out.innerText = message

# Attach the event to the button
btn = document.getElementById("generate-btn")
btn.addEventListener("click", generate_message)
