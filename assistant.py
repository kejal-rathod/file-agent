from google import genai


def create_file(filename: str, content: str) -> str:
    """Create a text file on the user's computer.

    Args:
        filename: What to call the file, for example notes.txt
        content: The text that goes inside the file.
    """
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"   [ hands: I created {filename} ]")
    return f"created {filename}"


def read_file(filename: str) -> str:
    """Read a text file that already exists on the user's computer.

    Args:
        filename: The name of the file to read, for example notes.txt
    """
    print(f"   [ hands: I read {filename} ]")
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"There is no file called {filename}."


client = genai.Client()

chat = client.chats.create(
    model="gemini-flash-lite-latest",
    config={
        "system_instruction": (
            "You are Kejal's assistant. When she asks for something to be "
            "written down, saved, or listed out, actually use your tools to "
            "create the file. Don't just describe it. Keep replies to one or two lines."
        ),
        "tools": [create_file, read_file],
    },
)

print("Assisstant is awake. Type 'quit' to stop.")

while True:
    ask = input("\nYou: ")

    if ask == "quit":
        break

    if ask.strip() == "":
        continue

    reply = chat.send_message(ask)
    print("Assistant:", reply.text or "(done — no words, check the [hands] line above)")
