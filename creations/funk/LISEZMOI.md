# Patins de minuit : clip funk 80 de 3 minutes
Morceau et images originaux, faits en code (aucun échantillon, aucune image extérieure). Sans rapport avec les boutiques.
- `musique.py` : le morceau (112 BPM, 84 mesures = 3:00) et sa partition. Besoin : `pip install numpy scipy numba`.
- `clip.js` + `clip.html` : les images, commandées par la partition. `rendu.js` : le rendu.
- Polices Shrikhand et Archivo Narrow : libres (licence OFL).

Refaire la vidéo (T = un dossier temporaire) :

    python3 musique.py T && node rendu.js T
    ffmpeg -i T/brut.wav -af "volume=-2.6dB,aresample=192000,alimiter=limit=0.84:level=false:attack=2:release=60,aresample=48000" -c:a pcm_s24le T/master.wav
    (cd T && printf "file part%d.mp4\n" 0 1 2 3 > l.txt && ffmpeg -f concat -i l.txt -i master.wav -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 256k -shortest -movflags +faststart patins-de-minuit.mp4)

Images fixes à des mesures données : `node rendu.js T img 9,29.2,60.5`
