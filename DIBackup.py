import requests
from bs4 import BeautifulSoup
import os


def download_images(url, save_folder):
    headers = {
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36 Edg/111.0.1661.44',}
        #"device":"PC","language":"zh_CN","engine":"Blink","browser":"Edge","system":"Windows","systemVersion":"11","platform":"Win32","isWebview":False,"isBot":False,"version":"111.0.1661.44"}"""

    headers = {
        'authority': 'www.bilibili.com',
        'method': 'GET',
        'path': '/',
        'scheme': 'https',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'cache-control': 'max-age=0',
        'cookie': 'buvid3=0CF965C0-E2E2-FB98-9711-EF67C4874FE308655infoc; b_nut=1679230907; buvid4=691CB94F-34C7-2D20-5FD6-81181E72FE8B08655-023031921-SbL/dGkNrxb0XPYw9Bk+dA%3D%3D',
        'dnt': '1',
        'sec-ch-ua': '"Microsoft Edge";v="111", "Not(A:Brand";v="8", "Chromium";v="111"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36 Edg/111.0.1661.44'
    }

    response = requests.get(url,headers=headers)
    i=0

    if response.status_code != 200:
        print(f"请求失败，状态码: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    images = soup.find_all("img")

    if not os.path.exists(save_folder):
        os.makedirs(save_folder)

    for idx, img in enumerate(images):
        img_url = img.get("src")

        try:
            if not img_url.startswith("http"):
                img_url = url + img_url

            img_response = requests.get(img_url, stream=True)

            if img_response.status_code == 200:
                with open(os.path.join(save_folder, f"image{idx}.jpg"), "wb") as f:
                    for chunk in img_response.iter_content(8192):
                        f.write(chunk)

                print(f"成功下载图片: {img_url}")
                i+=1
            else:
                print(f"请求图片失败，状态码: {img_response.status_code}")

        except Exception as e:
            print(f"下载图片时发生错误: {e}")
    return i


if __name__ == "__main__":
    try:
        target_url = input("Url:")  # 替换为你想要抓取图片的网站URL
        print()
        save_folder = "./Downloads"

        Number=download_images(target_url, save_folder)
    except Exception as e:
        print(f"程序运行出错：{e}")
    print(f"\n下载完成，共下载{Number}张图片")
    os.system("pause")
