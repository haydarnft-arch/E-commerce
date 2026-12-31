import subprocess
# plan rapproché gris : garde la partie sans logo sur le casque (dès l'image 62) et recadre la plaque jaune
subprocess.run('ffmpeg -v error -y -ss 2.5833 -i g2v.mp4 -vf crop=676:1202:0:36,scale=720:1280:flags=lanczos -c:v libx264 -crf 12 -pix_fmt yuv420p -c:a aac g2w.mp4'.split(),check=True)
