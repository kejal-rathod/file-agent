# file-agent

A terminal assistant that doesn't just talk back — it does things on my computer.

I ask for something in plain English and it creates real files, reads them, and works on what's inside them. No commands to memorise, no menu of options.

```
You: read tomorrow.txt, rewrite every line in Hindi, and save it as tomorrow-hindi.txt
   [ hands: I read tomorrow.txt ]
   [ hands: I created tomorrow-hindi.txt ]
Assistant: I've read tomorrow.txt, translated every line into Hindi, and saved it as tomorrow-hindi.txt.
```

One sentence, two different tools, in the right order — and I never named a single function.

## How it works

The model can't run code. What it gets is a **menu** of ordinary Python functions I wrote, plus a description of each one:

- `create_file(filename, content)` — writes a text file
- `read_file(filename)` — reads one back, and says so politely if it isn't there

The model reads that menu, decides which function fits the request, and the SDK runs the real function and hands the result back. So the thing steering its behaviour is the plain-English description above each function. Change the description, change what it reaches for.

## Run it

```bash
pip install -r requirements.txt
```

Set your Gemini API key as an environment variable called `GEMINI_API_KEY`, then:

```bash
py assistant.py
```

Type `quit` to stop.

## What I learned

- **A model only knows the tools you hand it.** Mine told me it couldn't read a file — and it was right; I'd written `read_file` but forgotten to add it to the tools list. It doesn't have secret access to anything.
- **`return` and `print` talk to different audiences.** `print` is for me watching the terminal. `return` goes back to the model, so it knows whether the job worked. A function that forgets to return still looks fine and leaves the model guessing.
- **The docstring isn't a comment, it's the instruction manual.** It's the part the model actually reads when choosing.
- **Handle the boring failures.** Asking for a file that doesn't exist would crash the whole program, so `read_file` catches that and returns a sentence instead — which the model can then explain in its own words.
- **`"w"` overwrites without asking.** Run it twice and the first version is gone. Something I want to fix.
- **When it looks broken, check the file before you change the code.** My Hindi output looked like empty boxes in the terminal — the text was perfect, the terminal just can't draw Devanagari.

## Next

Stop `"w"` from silently destroying an existing file, and give it a third hand: memory that survives closing the window.
