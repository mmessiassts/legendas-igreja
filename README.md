\# Legendas Igreja



Programa para Windows que transcreve a fala do microfone em tempo real e mostra o texto em tela cheia, para projeção na parede. Feito para que pessoas com deficiência auditiva possam acompanhar os cultos.

![Tela do programa em funcionamento](imagens/tela.png)

Funciona 100% offline, usando o Vosk com o modelo de português do Brasil.



\## Controles



\- `+` e `-`: aumentam e diminuem o tamanho da letra

\- `C`: limpa a tela

\- `Esc`: fecha o programa



\## Como rodar o código



1\. Instale o Python 3.12

2\. Crie e ative um ambiente virtual e rode `pip install vosk sounddevice`

3\. Baixe o modelo vosk-model-small-pt-0.3 em alphacephei.com/vosk/models e extraia dentro de uma pasta chamada `modelo`

4\. Execute `python projetor.py`



\## Gerar o executável



&#x20;   pyinstaller --noconfirm --onedir --noconsole --name LegendasIgreja --collect-all vosk --add-data "modelo;modelo" projetor.py



O programa fica em `dist\\LegendasIgreja`.

