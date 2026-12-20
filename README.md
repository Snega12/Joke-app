# Joke Break

A tiny Flask app that serves one joke at a time. The first joke arrives with the HTML. **Next joke** fetches a different one without refreshing the page.

## Demo

[![Watch the Joke Break walkthrough](docs/preview.jpg)](https://snega12.github.io/Joke-app/)

**[▶ Watch the 17-second demo](https://snega12.github.io/Joke-app/)** · [Download MP4](https://github.com/Snega12/Joke-app/raw/refs/heads/main/docs/demo.mp4)

Watch the joke change and see the JSON response behind each click.

## Run with Docker

```sh
docker build -t joke-break .
docker run --rm -p 127.0.0.1:5000:5000 joke-break
```

Open [Joke Break](http://127.0.0.1:5000).

## Run with Python

Use Python 3.10 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

## Try the API

```sh
curl 'http://127.0.0.1:5000/api/joke?exclude=0'
```

One possible response is

```json
{"id": 1, "joke": "What do you call fake spaghetti? An impasta!"}
```

Pass the previous ID as `exclude` to prevent an immediate repeat. Missing and invalid IDs allow any joke. IDs are positions in the [local joke list](app.py), so adding jokes requires no database or external service.
