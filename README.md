# JARVIS 2.0 — Android Python Starter

A Kivy-based Android assistant with:
- Chat-style GUI
- Cloud AI through an OpenAI-compatible Chat Completions API
- Local AI through an OpenAI-compatible local model server
- SQLite conversation history
- Basic built-in time/date/calculator/search commands

## Important Android notes

This is an Android-oriented Python project, not a Windows desktop app.
The GUI uses Kivy. The current starter is text-first. Native Android speech
recognition and text-to-speech are not wired into this first build yet; those
require Android bridge code and runtime microphone/audio permissions.

A local model server must be reachable from the phone. `127.0.0.1` means
the phone itself, not your laptop. For a server on your home network, set
`JARVIS_LOCAL_BASE_URL` to its LAN address and ensure the server allows
connections from your phone. Avoid exposing an unauthenticated model server
to the public internet.

## Run on Android for development

1. Install Pydroid 3 or another Android Python environment that supports Kivy.
2. Install Kivy and Requests in that environment.
3. Copy this project folder onto your phone.
4. Open `main.py` and run it.

Android Python distributions differ. If Kivy installation is unavailable in
your environment, use the Buildozer packaging route below.

## Build an APK (recommended packaging route)

Buildozer is generally run on Linux, not directly on Android.

1. On a Linux computer or Linux virtual machine, install Python, pip,
   Java, Git, and the Android SDK/NDK prerequisites required by Buildozer.
2. Install Buildozer: `pip install buildozer`
3. In this project directory, run: `buildozer android debug`
4. The APK will be created in `bin/`.
5. Transfer the APK to your Android phone and install it. Android may ask
   you to allow installation from that source.

Buildozer and Android toolchain versions change. Follow the current Buildozer
documentation if a dependency or SDK installation step differs.

## Configure cloud AI

Set environment variables before launching the app in a development setup:

- `OPENAI_API_KEY`: your secret API key
- `OPENAI_MODEL`: a model available to your API account
- `OPENAI_BASE_URL`: defaults to `https://api.openai.com/v1`

Do not hard-code your API key in `main.py`, commit it to Git, or share APKs
containing a private key. A production mobile app should call your own
authenticated backend so the key is not shipped to users' devices.

## Configure local AI

Set:
- `JARVIS_LOCAL_BASE_URL`, for example `http://192.168.1.20:1234/v1`
- `JARVIS_LOCAL_MODEL`, the model identifier accepted by that server

The server must implement the OpenAI-compatible `/chat/completions` endpoint.
The phone and server generally need to be on the same network.

## Current command examples

- `time`
- `date`
- `calculate 12 * (4 + 3)`
- `search Python Kivy tutorial`
- `who are you`

## Project structure

- `main.py`: Kivy app and chat UI
- `core/brain.py`: cloud/local AI client
- `core/memory.py`: SQLite conversation history
- `core/commands.py`: local command handlers
- `core/config.py`: configuration

## Safety and privacy

JARVIS does not have unrestricted control of the phone. Keep actions explicit,
ask before consequential actions, and only grant permissions that are needed.
Conversation history is stored locally in the app's data folder. Cloud AI
requests send the relevant conversation context to the configured provider.
