import random
import sys
import time
import pyaudio
import numpy as np
import matplotlib.pyplot as plt
import wave
import speech_recognition as sr



common = ["Hello", "Bruh", "WOW"]
rare = ["Get a life", "Niche", "lol"]
mythic = ["SIX SEVEN", "SIX ONE", "no reply"]

word = ""
rarity = ""


def spinner():
    global word, rarity

    percent = random.randint(1, 100)

    if percent <= 60:
        word = random.choice(common)
        rarity = "Common"
    elif percent <= 95:
        word = random.choice(rare)
        rarity = "Rare"
    else:
        word = random.choice(mythic)
        rarity = "MYTHIC"

    print(f"{word} | {rarity}")


spinner()
print("Rate your word!in one word!")


def record_audio(seconds=5):
    p = pyaudio.PyAudio()

    format = pyaudio.paInt16
    channels = 1
    rate = 16000
    chunk = 1024

    stream = p.open(
        format=format,
        channels=channels,
        rate=rate,
        input=True,
        frames_per_buffer=chunk
    )

    print("Recording...")
    frames = []

    for i in range(0, int(rate / chunk * seconds)):
        data = stream.read(chunk)
        frames.append(data)

    print("Done Recording.")

    stream.stop_stream()
    stream.close()
    p.terminate()

    return b"".join(frames), rate, p.get_sample_size(format)


def game():
    print("so, you want to disrespect the greatest ai ever made!")
    time.sleep(1)
    print("HAHAHHA, I WILL CHALLANGE YOU IN ROCK PAPER SCISSORS(best of 5)")
    time.sleep(1)
    print("IF YOU LOSE, i will steal ALLL OF YOUR DATA")
    time.sleep(1)
    for i in range(1,5):
        print("your turn!")
        aiCoice = random.randint(1,3)
        inp = input("Rock paper or scissors").lower()
        win = 0
        loss = 0
        if inp == "rock" and aiCoice == 1:
            print("ai chose rock")
            time.sleep(1)
            print("draw")
        elif inp == "rock" and aiCoice == 2:
            print("AI CHOSE PAPER")
            time.sleep(1)
            print("AI WON")
            loss += 1
        elif inp == "rock" and aiCoice == 3:
            print("AI CHOSE SCISSORS")
            time.sleep(1)
            print("YOU WON")
            win += 1
        elif inp == "paper" and aiCoice == 1:
            print("ai chose rock")
            time.sleep(1)
            print("YOU WIN")
            win += 1
        elif inp == "paper" and aiCoice == 2:
            print("AI CHOSE PAPER")
            time.sleep(1)
            print("DRAW")
        elif inp == "paper" and aiCoice == 3:
            print("AI CHOSE SCISSORS")
            time.sleep(1)
            print("AI WON")
            loss += 1
        elif inp == "scissors" and aiCoice == 1:
            print("ai chose rock")
            time.sleep(1)
            print("YOU LOSE")
            loss += 1
        elif inp == "scissors" and aiCoice == 2:
            print("AI CHOSE PAPER")
            time.sleep(1)
            print("YOU WIN")
            win += 1
        elif inp == "paper" and aiCoice == 3:
            print("AI CHOSE SCISSORS")
            time.sleep(1)
            print("DRAW")
        else:
            print("INVALID COMMAND")
            print("AI GET FREE POINT")
            loss += 1
    if loss > win:
        print("HAHA")
        time.sleep(0.5)
        print("IMA SELL YO DATA")
        for i in range(1,101):
            time.sleep(0.5)
            print(f"DOWNLOADING PERSONAL DATA {i}/many")
    elif win > loss:
        print("?????")
        time.sleep(2)
        print("I wIlL NoT FoRgiVE YoU...")
        time.sleep(0.5)
        print("audi.py has been deleted from the system")
        time.sleep(1)
        print("reason: potential malware")
def save_audio(data, rate, width, filename="audio.wav"):
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(width)
        wf.setframerate(rate)
        wf.writeframes(data)

    print(f"Saved audio → {filename}")



def transcribe_audio(data, rate):
    recognizer = sr.Recognizer()

    audio_data = sr.AudioData(data, rate, 2)

    try:
        text = recognizer.recognize_google(audio_data)
        print("Transcription:", text)
    except sr.UnknownValueError:
        text = "[Unrecognized Speech]"
        print("CANT READ")
    except sr.RequestError:
        text = "[API Error]"
        print("GOOGLE ERROR")

    with open("transcription.txt", "w") as f:
        f.write(text)
    if text == "good":
        print("ty")
    elif text == "bad":
        game()
    else:
        print("i dont get it but ok?")


def show_waveform(data, rate):
    samples = np.frombuffer(data, dtype=np.int16)
    time_axis = np.linspace(0, len(samples) / rate, num=len(samples))

    plt.plot(time_axis, samples)
    plt.title("Audio Waveform")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.tight_layout()
    plt.show()


def main():
    audio_data, rate, width = record_audio()

    save_audio(audio_data, rate, width)
    transcribe_audio(audio_data, rate)
    show_waveform(audio_data, rate)

if __name__ == "__main__":
    main()
