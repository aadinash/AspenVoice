# AspenVoice — Surgical Pre-Op Assistant

AspenVoice records (or accepts text of) a surgeon-patient pre-operative conversation and uses AI to generate a structured pre-op report. The report highlights critical information at a glance, provides evidence-based surgical guidance with citations, flags potential risks, and summarizes the conversation.

---

## What You Need Before Starting

- **An OpenAI API key.** Feel free to use the one I have provided.
- **An internet connection** (the app calls the OpenAI API online).

---

## Setup Instructions — Mac

### Step 1: Open Terminal

Terminal is a built-in app on every Mac. Here is how to open it:

1. Press **Command + Space** on your keyboard. This opens Spotlight Search.
2. Type **Terminal** and press **Enter**.

A window with a text prompt will appear. This is where you will type all of the commands below.

### Step 2: Install Python (if you don't already have it)

Type the following command into Terminal and press **Enter**:

```bash
python3 --version
```

- If you see something like `Python 3.x.x`, you already have Python and can skip to Step 3.
- If you see `command not found` or an error, you need to install Python:
  1. Go to [python.org/downloads](https://www.python.org/downloads/) in your web browser.
  2. Click the big yellow **Download Python** button.
  3. Open the downloaded file and follow the installer prompts (just keep clicking **Continue** / **Agree** / **Install**).
  4. Once finished, close Terminal completely (press **Command + Q**), reopen it (Step 1), and try `python3 --version` again to confirm it works.

### Step 3: Install Git (if you don't already have it)

Type the following command into Terminal and press **Enter**:

```bash
git --version
```

- If you see a version number, you already have Git and can skip to Step 4.
- If a pop-up appears asking you to install developer tools, click **Install** and wait for it to finish. Then try the command again.

### Step 4: Download the project

When you open Terminal, you start in your **home folder** (usually `/Users/your-username`). The next command will download the project into that location. If you would rather put it somewhere specific, like your Desktop, type this first:

```bash
cd ~/Desktop
```

Now, type the following command and press **Enter**:

```bash
git clone https://github.com/aadinash/AspenVoice.git
```

This creates a new folder called `AspenVoice` (inside whatever folder you are currently in) and downloads all the project files into it. You should see some progress messages as it downloads.

> **Note:** If the repository URL above doesn't work, ask the person who shared this project with you for the correct link and replace it in the command.

### Step 5: Go into the project folder

Now you need to move into the folder that was just created. In Terminal, `cd` stands for **"change directory"** — it's how you navigate into a folder. Type:

```bash
cd AspenVoice
```

You won't see any output, but notice that your Terminal prompt now shows `AspenVoice` in it, confirming you are inside the project folder. All the commands from this point forward need to be run from inside this folder.

### Step 6: Create a virtual environment

A virtual environment is like a clean workspace that keeps this project's software separate from everything else on your computer. Type:

```bash
python3 -m venv venv
```

Then activate it:

```bash
source venv/bin/activate
```

You should see `(venv)` appear at the beginning of your Terminal prompt. This means you are inside the virtual environment.

### Step 7: Install the project's dependencies

```bash
pip install -r requirements.txt
```

This downloads the libraries the project needs (Flask, OpenAI, etc.). Wait for it to finish.

### Step 8: Add your OpenAI API key

You need to create a small configuration file that holds your API key. Type:

```bash
echo "OPENAI_API_KEY=paste-your-key-here" > .env
```

**Important:** Replace `paste-your-key-here` with the actual API key you copied from OpenAI's website (from the "What You Need" section above). The command should look something like:

```bash
echo "OPENAI_API_KEY=sk-abc123yourActualKeyHere" > .env
```

### Step 9: Run the app

```bash
python3 app.py
```

You should see output that includes something like:

```
 * Running on http://127.0.0.1:5001
```

### Step 10: Open the app in your browser

Open **Safari**, **Chrome**, or any web browser and go to:

```
http://127.0.0.1:5001
```

You should see the AspenVoice interface. You can now record audio or paste conversation text to generate a report.

### To stop the app

Go back to Terminal and press **Control + C** (hold the Control key and press C). This stops the server.

### To run the app again later

Every time you come back to work on this project, open Terminal and navigate back into the project folder. If you cloned it to your Desktop, that would be:

```bash
cd ~/Desktop/AspenVoice
```

If you cloned it into your home folder (the default), it would just be:

```bash
cd AspenVoice
```

Then activate the virtual environment and start the app:

```bash
source venv/bin/activate
python3 app.py
```

Then open `http://127.0.0.1:5001` in your browser.

---

## Setup Instructions — Windows

### Step 1: Open PowerShell

1. Click the **Start** button (Windows icon in the bottom-left corner of your screen), or press the **Windows key** on your keyboard.
2. Type **PowerShell**.
3. Click **Windows PowerShell** from the results.

A blue window with a text prompt will appear. This is where you will type all of the commands below.

### Step 2: Install Python (if you don't already have it)

Type the following command into PowerShell and press **Enter**:

```powershell
python --version
```

- If you see something like `Python 3.x.x`, you already have Python and can skip to Step 3.
- If you see an error, or it opens the Microsoft Store, you need to install Python:
  1. Go to [python.org/downloads](https://www.python.org/downloads/) in your web browser.
  2. Click the big yellow **Download Python** button.
  3. **IMPORTANT:** When the installer opens, check the box at the bottom that says **"Add Python to PATH"** before clicking anything else. This is critical.
  4. Then click **Install Now** and wait for it to finish.
  5. Close PowerShell completely and reopen it (Step 1). Type `python --version` again to confirm it works.

### Step 3: Install Git (if you don't already have it)

Type the following command into PowerShell and press **Enter**:

```powershell
git --version
```

- If you see a version number, you already have Git and can skip to Step 4.
- If you see an error:
  1. Go to [git-scm.com/downloads/win](https://git-scm.com/downloads/win) in your browser.
  2. Download the installer and run it.
  3. During installation, you can accept all the default options — just keep clicking **Next** and then **Install**.
  4. Once finished, close PowerShell completely and reopen it (Step 1). Type `git --version` again to confirm it works.

### Step 4: Download the project

When you open PowerShell, you start in your **home folder** (usually `C:\Users\your-username`). The next command will download the project into that location. If you would rather put it somewhere specific, like your Desktop, type this first:

```powershell
cd ~\Desktop
```

Now, type the following command and press **Enter**:

```powershell
git clone https://github.com/aadinash/AspenVoice.git
```

This creates a new folder called `AspenVoice` (inside whatever folder you are currently in) and downloads all the project files into it. You should see some progress messages as it downloads.

> **Note:** If the repository URL above doesn't work, ask the person who shared this project with you for the correct link and replace it in the command.

### Step 5: Go into the project folder

Now you need to move into the folder that was just created. In PowerShell, `cd` stands for **"change directory"** — it's how you navigate into a folder. Type:

```powershell
cd AspenVoice
```

You won't see any output, but notice that the path shown in your PowerShell prompt now ends with `AspenVoice`, confirming you are inside the project folder. All the commands from this point forward need to be run from inside this folder.

### Step 6: Create a virtual environment

```powershell
python -m venv venv
```

Then activate it:

```powershell
venv\Scripts\Activate
```

You should see `(venv)` appear at the beginning of your PowerShell prompt.

> **If you get an error about "running scripts is disabled":** Type the following command first, then try the activate command again:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```
> When it asks you to confirm, type **Y** and press **Enter**.

### Step 7: Install the project's dependencies

```powershell
pip install -r requirements.txt
```

Wait for it to finish downloading everything.

### Step 8: Add your OpenAI API key

You need to create a small configuration file. Type:

```powershell
echo OPENAI_API_KEY=paste-your-key-here > .env
```

**Important:** Replace `paste-your-key-here` with the actual API key you copied from OpenAI's website (from the "What You Need" section above). The command should look something like:

```powershell
echo OPENAI_API_KEY=sk-abc123yourActualKeyHere > .env
```

### Step 9: Run the app

```powershell
python app.py
```

You should see output that includes something like:

```
 * Running on http://127.0.0.1:5001
```

### Step 10: Open the app in your browser

Open **Edge**, **Chrome**, or any web browser and go to:

```
http://127.0.0.1:5001
```

You should see the AspenVoice interface. You can now record audio or paste conversation text to generate a report.

### To stop the app

Go back to PowerShell and press **Ctrl + C** (hold the Ctrl key and press C). This stops the server.

### To run the app again later

Every time you come back to work on this project, open PowerShell and navigate back into the project folder. If you cloned it to your Desktop, that would be:

```powershell
cd ~\Desktop\AspenVoice
```

If you cloned it into your home folder (the default), it would just be:

```powershell
cd AspenVoice
```

Then activate the virtual environment and start the app:

```powershell
venv\Scripts\Activate
python app.py
```

Then open `http://127.0.0.1:5001` in your browser.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `python3: command not found` (Mac) | Make sure Python is installed (Step 2 in Mac instructions). |
| `python: command not found` (Windows) | Make sure Python is installed **and** "Add Python to PATH" was checked (Step 2 in Windows instructions). Restart PowerShell after installing. |
| `pip: command not found` | Make sure you activated the virtual environment first (the `source venv/bin/activate` or `venv\Scripts\Activate` step). |
| Error about "running scripts is disabled" (Windows) | Run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` in PowerShell, then try again. |
| `ModuleNotFoundError: No module named 'flask'` | You need to install dependencies. Make sure your virtual environment is activated, then run `pip install -r requirements.txt`. |
| The browser says "This site can't be reached" | Make sure the app is still running in your Terminal/PowerShell (you should see the server output). If you accidentally closed it, run `python3 app.py` (Mac) or `python app.py` (Windows) again. |
| `openai.AuthenticationError` or API key error | Double-check that your `.env` file contains the correct API key. Open it in a text editor and make sure it reads `OPENAI_API_KEY=sk-your-actual-key` with no extra spaces or quotes. |
