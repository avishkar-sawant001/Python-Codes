def format_message(msg, channel = "Inbox"):
    return channel + " " + msg

print(format_message("Hello"))
print(format_message("Hi", "Friends"))
print(format_message("Good Morning", channel = "Family"))

while True:
    msg = input("Enter Message :")
    if msg != "":
        break

channel = input("Enter Channel Name :")

if channel == "":
    print(format_message(msg))
else:
    print(format_message(msg, channel))
