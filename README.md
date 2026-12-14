# Anima Studio · 0.1
 
Editor vertical experimental para navegador · Experimental vertical video editor

**Baixe o ZIP, extraia e abra index.html.** O editor funciona localmente. A gravação WebM ainda precisa de validação no Android. [Como contribuir](CONTRIBUTING.md)
## Português

Abra index.html em um navegador moderno. A demonstração do cristal está incorporada. A página não envia arquivos. Para experimentar, use **Abrir projeto** e selecione exemplo.json com a demonstração ainda aberta. Aperte Assistir. O corte vai de 1 a 3 segundos, com a legenda no primeiro segundo e volume de 42%.

Para editar seu vídeo, escolha **+ Vídeo**, arraste o controle de posição e marque o início e o fim. Use uma frase curta. Os tempos da legenda são absolutos no vídeo original. A imagem inteira é preservada em tela vertical com barras quando necessário. Salvar projeto baixa um JSON sem mídia. Para continuar na outra edição, carregue primeiro o mesmo vídeo e depois o JSON. O JSON contém o nome do arquivo. Revise antes de compartilhar.

A exportação WebM usa MediaRecorder em tempo real e depende do navegador, codecs e memória. Deixe a aba aberta. No celular, comece com 360p no Lite. A prévia é de 360 × 640. A captura pode perder quadros. Versão experimental com um trecho, uma legenda e o volume do áudio original. O cristal é um exemplo pré-renderizado. Não há modelagem 3D ou múltiplas faixas nesta versão.

## English

Open index.html offline. Use Abrir projeto to load exemplo.json over the built-in demo. Assistir plays the selection. For your own footage choose + Vídeo, set start and end in seconds, enter one caption with absolute source times, and adjust volume. Salvar projeto saves settings only. Open the original video before loading its JSON in either edition. Project files include the original filename. WebM recording needs browser support and an active tab. One clip, one caption and source audio only. The crystal is pre-rendered.

## Desenvolvimento / Development

Source is inline in index.html. demo.py regenerates demo.webm with Python, Pillow and FFmpeg. The embedded copy stays unchanged unless replaced. For a cross-edition logic test, place both folders side by side and run node anima-lite/verify.cjs from the parent folder. It writes exemplo.json there using a simulated DOM. Test playback, export and layout separately on physical devices. Include browser, screen size and steps in bug reports. Do not submit private media.

## MP4 local / Local MP4

Python 3, FFmpeg with libx264, drawtext and FFprobe. Tested on Linux. From this folder run

    python3 exportar.py exemplo.json demo.webm resultado.mp4 --width 1080

Widths 720, 1080 and 2160. CPU encoding. Existing files are preserved. Caption fonts and scaling may differ from the browser. Use trusted local files only.

## Licença / License

[MIT](LICENSE) · © 2026 ribeiiromarquesalerrandro-ux
