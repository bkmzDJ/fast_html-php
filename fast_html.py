import os
import time
import datetime
import sys
from plyer import notification
a = str(datetime.date.today())
i = 1
while os.path.isdir(a + "(" + str(i) + ")"):
    i += 1
nf = a + "(" + str(i) + ")"
os.mkdir(nf)
os.chdir(nf)
with open('index.html', 'w+', encoding='utf-8') as f:
    f.write('<!DOCTYPE html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <link rel="stylesheet" href="./assets/css/style.css">\n    <title>Document</title>\n  </head>\n  <body>\n    \n  </body>\n</html>')
os.mkdir("assets")
os.chdir("assets")
os.mkdir("css")
os.mkdir("img")
os.mkdir("font")
os.mkdir("script")
os.chdir("script")
with open('script.js', 'w+', encoding='utf-8') as f:
    f.write('//JAVA SCRIPT CODE:')
os.chdir("../css")
with open('style.css', 'w+', encoding='utf-8') as f:
    f.write('*{\n    box-sizing: border-box;\n}')
os.chdir("../..")
notification.notify(
    title='Файл создан',
    message='Файл'+ nf +' был успешно создан, путь файла:\n'+os.getcwd(),
    app_name='Мое Python приложение',
    timeout=10
)
time.sleep(5)
sys.exit(0)