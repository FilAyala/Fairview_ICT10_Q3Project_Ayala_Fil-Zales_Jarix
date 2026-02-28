from pyscript import document, display



def team_check(e):
    yn1 = document.querySelector('input[name="yn1"]:checked').value
    yn2 = document.querySelector('input[name="yn2"]:checked').value
    grade = int(document.getElementById("grade").value)
    section = document.getElementById("section").value

    if yn1 == "yes" and yn2 == "yes":   
        if grade == 7 and section == "emerald": #this whole block checks and matches the data you input (your grade and section) to a specific team IF you have both med clearance and registered online
            display("Congratulations, you are a Blue Bear!", target="msg")

        elif grade == 7 and section == "ruby":
            display("Congratulations, you are a Yellow Tiger!", target="msg")

        elif grade == 7 and section == "sapphire":
            display("Congratulations, you are a Red Bulldog!", target="msg")

        elif grade == 7 and section == "topaz":
            display("Congratulations, you are a Green Hornet!", target="msg")

        elif grade == 7 and section == "jade":
            display("Congratulations, you are a Yellow Tiger!", target="msg")

        elif grade == 8 and section == "emerald":
            display("Congratulations, you are a Yellow Tiger!", target="msg")

        elif grade == 8 and section == "ruby":
            display("Congratulations, you are a Red Bulldog!", target="msg")

        elif grade == 8 and section == "sapphire":
            display("Congratulations, you are a Green Hornet!", target="msg")

        elif grade == 8 and section == "topaz":
            display("Congratulations, you are a Blue Bear!", target="msg")

        elif grade == 8 and section == "jade":
            display("Congratulations, you are a Blue Bear!", target="msg")

        elif grade == 9 and section == "emerald":
            display("Congratulations, you are a Green Hornet!", target="msg")

        elif grade == 9 and section == "ruby":
            display("Congratulations, you are a Blue Bear!", target="msg")

        elif grade == 9 and section == "sapphire":
            display("Congratulations, you are a Yellow Tiger!", target="msg")

        elif grade == 9 and section == "topaz":
            display("Congratulations, you are a Red Bulldog!", target="msg")

        elif grade == 9 and section == "jade":
            display("Congratulations, you are a Green Hornet!", target="msg")

        elif grade == 10 and section == "emerald":
            display("Congratulations, you are a Red Bulldog!", target="msg")

        elif grade == 10 and section == "ruby":
            display("Congratulations, you are a Green Hornet!", target="msg")

        elif grade == 10 and section == "sapphire":
            display("Congratulations, you are a Yellow Tiger!", target="msg")

        elif grade == 10 and section == "topaz":
            display("Congratulations, you are a Blue Bear!", target="msg")

        elif grade == 10 and section == "jade":
            display("Congratulations, you are a Yellow Tiger!", target="msg")

    elif yn1 != "yes" and yn2 == "yes": #the next 2 lines of code reminds you to do a certain thing if one you either havent registered or have med clearance
        display("Please register online first before checking your team.", target="msg")

    elif yn2 != "yes" and yn1 == "yes":
        display("Please obtain medical clearance from your doctor first.", target="msg")

    elif yn1 != "yes" and yn2 != "yes": 
        display("Please obtain medical clearance and register online first before proceeding.", target="msg")

    else:#default line of code if they have not selected any data at all
        display("Please double check the data you have input", target="msg")