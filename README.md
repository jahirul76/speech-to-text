# Speech to text
A small example project that demonstrates using the Google Speech Recognition API via the `speech_recognition` Python package and a system audio driver (PyAudio / PortAudio) to capture microphone audio and transcribe it.

# Note: 

1. pyAudio has portAudio as a dependency, you first have to install portaudio. 
1. `$ brew install portaudio`. 
1. `$ uv add speechrecognition pyaudio`


# Run
```
$ source .venv/bin/activate
$ python3 main.py
```
or using `uv`
```
$ uv run main.py
```
