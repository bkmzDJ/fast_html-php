import os
import sys
a = "projectsite"
i = 1
while os.path.isdir(a + str(i) + ".local"):
    i += 1
nf = a+str(i)+".local"
os.mkdir(nf)
os.chdir(nf)
os.mkdir(".osp")
os.chdir(".osp")
with open ("project.ini", "w+", encoding="utf-8") as file:
    file.write(f"[{nf}]\n\nhttp_engine = Apache\nphp_engine  = PHP-8.0\nweb_root = {{base_dir}}\public")
os.chdir("../")
os.mkdir("public")
os.chdir("public")
with open ("index.php", "w+", encoding="utf-8") as file:
    file.write('<!DOCTYPE html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n    <link rel="stylesheet" href="./assets/css/style.css">\n    <title>Document</title>\n  </head>\n  <body>\n\n  \t<?php\n\n\t\t?>\n\n  </body>\n</html>')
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
sys.exit(0)