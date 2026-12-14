from pyscript import document

grade7 = {"Jake Santos", "Mark Reyes", "John Cruz"}
grade8 = {"Daniel Garcia", "Michael Torres", "Joshua Mendoza"}
grade9 = {"Adrian Flores", "Nathan Ramos"}
grade10 = {"Gabriel Castillo", "Ethan Navarro"}

club_members = grade7 | grade8 | grade9 | grade10


def show_members():
    """Display all members in alphabetical order and update the count."""
    member_output = document.getElementById("member-output")
    member_output.innerHTML = ""

    for name in sorted(club_members):
        item = document.createElement("li")
        item.innerText = name
        member_output.appendChild(item)

    document.getElementById("total-count").innerText = str(len(club_members))


def show_result(message, text_class, background):
    """Show a colored message below the form."""
    result = document.getElementById("result")
    result.innerText = message
    result.classList.remove("d-none", "text-success", "text-warning", "text-danger")
    result.classList.add(text_class)
    result.style.backgroundColor = background


def add_member(event):
    """Check the input and add the student if they are not yet a member."""
    event.preventDefault()  # stops the form from reloading the page

    first_name = document.getElementById("first-name").value.strip()
    last_name = document.getElementById("last-name").value.strip()

    if not first_name or not last_name:
        show_result("Please enter both a first name and a last name.",
                    "text-danger", "#451d1d")
        return

    full_name = first_name.title() + " " + last_name.title()

    if full_name in club_members:
        show_result(f"{full_name} is already a member.",
                    "text-warning", "#453a1d")
        return

    club_members.add(full_name)
    show_result(f"Congratulations {full_name}! You are now part of the Car Enthusiast Club.",
                "text-success", "#173b27")

    document.getElementById("member-form").reset()
    show_members()


show_members()