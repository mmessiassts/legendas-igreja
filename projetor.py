import json
import queue
import threading
import tkinter as tk
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import os
import sys


def caminho(relativo):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relativo)

TAXA = 16000
MAX_LINHAS = 3
TAMANHO_FONTE = 54
DISPOSITIVO = None

modelo = Model(caminho("modelo/vosk-model-small-pt-0.3"))
rec = KaldiRecognizer(modelo, TAXA)
fila_audio = queue.Queue()
fila_texto = queue.Queue()


def callback(indata, frames, time, status):
    fila_audio.put(bytes(indata))


def reconhecer():
       with sd.RawInputStream(samplerate=TAXA, blocksize=4000, dtype="int16",
                           channels=1, device=DISPOSITIVO, callback=callback):
        while True:
            dados = fila_audio.get()
            if rec.AcceptWaveform(dados):
                texto = json.loads(rec.Result())["text"]
                fila_texto.put(("final", texto))
            else:
                parcial = json.loads(rec.PartialResult())["partial"]
                fila_texto.put(("parcial", parcial))


janela = tk.Tk()
janela.configure(bg="black")
janela.attributes("-fullscreen", True)
janela.bind("<Escape>", lambda e: janela.destroy())

rotulo = tk.Label(
    janela, text="", fg="white", bg="black",
    font=("Arial", TAMANHO_FONTE, "bold"),
    wraplength=janela.winfo_screenwidth() - 100, justify="center",
)
rotulo.pack(expand=True, fill="both", padx=50)

linhas = []
parcial_atual = ""


def atualizar():
    global parcial_atual
    while not fila_texto.empty():
        tipo, texto = fila_texto.get()
        if tipo == "final":
            if texto:
                linhas.append(texto)
                del linhas[:-MAX_LINHAS]
            parcial_atual = ""
        else:
            parcial_atual = texto
    exibir = linhas + ([parcial_atual] if parcial_atual else [])
    rotulo.config(text="\n".join(exibir[-MAX_LINHAS:]))
    janela.after(100, atualizar)

def mudar_fonte(delta):
    global TAMANHO_FONTE
    TAMANHO_FONTE = max(20, TAMANHO_FONTE + delta)
    rotulo.config(font=("Arial", TAMANHO_FONTE, "bold"))


def limpar(event=None):
    global parcial_atual
    linhas.clear()
    parcial_atual = ""


for tecla in ("<plus>", "<equal>", "<KP_Add>"):
    janela.bind(tecla, lambda e: mudar_fonte(6))
for tecla in ("<minus>", "<KP_Subtract>"):
    janela.bind(tecla, lambda e: mudar_fonte(-6))
janela.bind("<c>", limpar)
threading.Thread(target=reconhecer, daemon=True).start()
atualizar()
janela.mainloop()