import requests
from bs4 import BeautifulSoup
import os
from time import sleep
#from random import random
from datetime import datetime


def download_images(url, save_folder):
    headers = {
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36 Edg/111.0.1661.44',}
        #"device":"PC","language":"zh_CN","engine":"Blink","browser":"Edge","system":"Windows","systemVersion":"11","platform":"Win32","isWebview":False,"isBot":False,"version":"111.0.1661.44"}"""

    response = requests.get(url,headers=headers,timeout=100)

    if response.status_code != 200:
        print(f"请求失败，状态码: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    images = soup.find_all("img")

    if not os.path.exists(save_folder):
        os.makedirs(save_folder)

    i = 0

    for idx, img in enumerate(images):
        img_url = img.get("src")

        try:
            if not img_url.startswith("http"):
                img_url = url + img_url

            img_response = requests.get(img_url, stream=True)

            #t = random() * 3.14
            #sleep(t)

            if img_response.status_code == 200:
                if img_url.endswith("svg"):
                    format = "svg"
                elif img_url.endswith("webp"):
                    format = "webp"
                else:
                    format = "jpg"
                with open(os.path.join(save_folder, f"image{idx}.{format}"), "wb") as f:
                    for chunk in img_response.iter_content(8192):
                        f.write(chunk)

                print(f"成功下载图片 {img_url} 至 image{idx}.{format}")
                i += 1
            else:
                print(f"请求图片失败，状态码: {img_response.status_code}")

        except Exception as e:
            print(f"下载图片时发生错误: {e}")

        #print(f"冷却{round(t,2)}s")
    return i


if __name__ == "__main__":
    target_url = input("Url:")  # 替换为你想要抓取图片的网站URL
    print()
    #save_folder = "./Downloads " + str(datetime.now()).split(" ",1)[0]
    save_folder = "./Downloads " + str(datetime.now().date()) +f" {datetime.now().hour}-{datetime.now().minute}-{datetime.now().second}"
    b = True

    while True:
        try:

            Number = download_images(target_url, save_folder)
            print(f"\n下载完成，共下载{Number}张图片")
            break
        except Exception as e:
            if str(e).startswith("Invalid URL")&b==True:
                target_url = "https://" + target_url
                print("已将网址更换为:"+target_url, end="\n\n")
                b = False
            else:
                print(f"程序运行出错：{e}")
                break
    os.system("pause")
