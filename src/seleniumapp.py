from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
from ollamalargemodel import Summarize
import time

modelname = Summarize()

import undetected_chromedriver as uc
# driver = webdriver.Chrome(options=chrome_options)
# driver = uc.Chrome(headless=True,use_subprocess=True)

#pip install webdriver-manager
# Optional: Use webdriver-manager to avoid managing binaries manually
# from webdriver_manager.chrome import ChromeDriverManager

# # Method 1: Using webdriver-manager (Recommended)
# service_obj = Service(ChromeDriverManager().install())
# service_obj = Service(executable_path=r"C:\Users\Ajetunmobi\Goaija\chrome-win64\chrome.exe")

# def bypass_captcha_indeed():
#     try: 
#         print("Bypassing CAPTCHA if present...") 
#         # time.sleep(5)  # Wait for potential CAPTCHA to load
#         header = driver.find_element(By.ID, "header")
#         if header.text == "Additional Verification Required":
#             chexkbox_div = driver.find_element(By.ID, "cqfu9")
#             WebDriverWait(driver,40).until(
#                 EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='checkbox']"))
#             )
#             input_box= chexkbox_div.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
#             input_box.click()
#         else:
#             pass
#     except Exception as e:
#         print("An error occurred:", e)


# get_started = driver.find_element(By.CSS_SELECTOR,".css-1yxihf5.e8ju0x50")

chrome_options = Options()
# Use the newer headless mode for better functionality (Chrome version 109+)
chrome_options.add_argument("--headless=new") 
# lunch in private mode to disable session cache
chrome_options.add_argument("--incognito")
# disable images 
prefs = {"profile.managed_default_content_settings.images":2}
chrome_options.add_experimental_option("prefs",prefs)

async def TrendingData():
    # driver = uc.Chrome(headless=False,use_subprocess=True) 
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.get("https://www.bbc.com/")
    driver.implicitly_wait(10)
    data=[]
    try:
        driver.implicitly_wait(10)
        trending_div= driver.find_element(By.CSS_SELECTOR, "div.sc-528af184-6[data-testid='card-text-wrapper']")
        anchor_tags= trending_div.find_elements(By.TAG_NAME, "a")
        time_of_post = "LIVE"
        try:
            time_of_post = trending_div.find_element(By.CSS_SELECTOR, "span.sc-1907e52a-1[data-testid='card-metadata-lastupdated']").text
        except Exception as e:
            pass

        print("Trending Articles:")
        for anchor in anchor_tags:
            print(anchor.get_attribute("href"), "-", anchor.text)
            data.append({"href": anchor.get_attribute("href"),"time":time_of_post, "text": anchor.text})
        
        print("error")
        more_trending= driver.find_element(By.CLASS_NAME, "sc-cd6075cf-0")
        more_trending_href= more_trending.find_elements(By.TAG_NAME, 'a')
        more_trending_text= more_trending.find_elements(By.CSS_SELECTOR, "h2[data-testid='card-headline']")
        more_trending_time= more_trending.find_elements(By.CSS_SELECTOR, "span[data-testid='card-metadata-lastupdated']")
        print("error",len(more_trending_href), len(more_trending_text), len(more_trending_time))
        bal=0
        if(len(more_trending_href) > len(more_trending_time)):
            bal= len(more_trending_href) - len(more_trending_time)
        for i in range(len(more_trending_time)):
            data.append({
                "href": more_trending_href[i+bal].get_attribute("href"),
                "text": more_trending_text[i+bal].text,
                "time": more_trending_time[i].text
            })
        driver.quit()
        return data
    
    except Exception as e:
        print("An error occurred while fetching trending data:", e)
        pass

async def Get_Related_Data(argument):
    # driver = uc.Chrome(headless=True,use_subprocess=True)
    # driver = webdriver.Chrome(options=chrome_options)
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    data=[]
    if argument not in ["news", "business", "health", "innovation", "travels"]:
        driver.get("https://edition.cnn.com/")
        div_cover = ""
        if(argument=="entertainment"):
            try:
                div_cover = driver.find_element(By.CSS_SELECTOR, "a.header__nav-item-link[href='https://edition.cnn.com/entertainment']")
                div_cover.click()
            except Exception as e:
                try:
                    div_cover = driver.find_element(By.CSS_SELECTOR, "a.subnav__section-link[href='https://edition.cnn.com/entertainment']")
                    div_cover.click()
                except Exception as j:
                    print("error occured",j)
        else:
            try:
                div_cover = driver.find_element(By.CSS_SELECTOR, "a.header__nav-item-link[href='https://edition.cnn.com/politics']")
                div_cover.click()
            except Exception as e:
                try:
                    div_cover = driver.find_element(By.CSS_SELECTOR, "a.subnav__section-link[href='https://edition.cnn.com/politics']")
                    div_cover.click()
                except Exception as j:
                    print("error occured in politics",j)

        print("just clicked entertainment")
        driver.implicitly_wait(10)
        div_with_data = driver.find_element(By.CLASS_NAME, "container_lead-plus-headlines__cards-wrapper")
        soup = BeautifulSoup(div_with_data.get_attribute("outerHTML"), 'lxml') 
        li_tags = list(set(soup.find_all("a")))
        text_data = soup.find_all('span',class_='container__headline-text')

        for i in range(len(text_data)):
            data.append({
                "href": li_tags[i]['href'],
                "text": text_data[i].text,
                "time": "now"
            })
        driver.quit()
        return data
    
    driver.get("https://www.bbc.com/")
    driver.implicitly_wait(10)
    if argument == "news":
        news_btn = driver.find_element(By.CSS_SELECTOR, "a.sc-5eaafc6a-4[href='/news']")
        news_btn.click()

    if argument == "business":
        business_btn = driver.find_element(By.CSS_SELECTOR, "a.sc-5eaafc6a-4[href='/business']")
        business_btn.click()

    if argument == "health":
        business_btn = driver.find_element(By.CSS_SELECTOR, "a.sc-5eaafc6a-4[href='/health']")
        business_btn.click()

    if argument == "innovation":
        business_btn = driver.find_element(By.CSS_SELECTOR, "a.sc-5eaafc6a-4[href='/innovation']")
        business_btn.click()

    if argument == "travels":
        business_btn = driver.find_element(By.CSS_SELECTOR, "a.sc-5eaafc6a-4[href='/travel']")
        business_btn.click()
    
    if argument== "travels" or argument=="health":
        news_div = driver.find_element(By.CLASS_NAME, "sc-4a8cfc24-2")
        more_trending_href= news_div.find_elements(By.TAG_NAME, 'a')
        more_trending_text= news_div.find_elements(By.CSS_SELECTOR, "h2[data-testid='card-headline']")
        print("error",len(more_trending_href), len(more_trending_text))

        for i in range(len(more_trending_href)):
            data.append({
                "href": more_trending_href[i].get_attribute("href"),
                "text": more_trending_text[i].text,
                "time": "now"
            })

        driver.quit()
        return data

    driver.implicitly_wait(10)
    news_div = driver.find_element(By.CLASS_NAME, "sc-cd6075cf-0")
    more_trending_href= news_div.find_elements(By.TAG_NAME, 'a')
    more_trending_text= news_div.find_elements(By.CSS_SELECTOR, "h2[data-testid='card-headline']")
    more_trending_time= news_div.find_elements(By.CSS_SELECTOR, "span[data-testid='card-metadata-lastupdated']")
    print("error",len(more_trending_href), len(more_trending_text), len(more_trending_time))
    bal = 0

    if(len(more_trending_href) > len(more_trending_time)):
        bal = len(more_trending_href) - len(more_trending_time)
    
    for i in range(len(more_trending_time)):
        data.append({
            "href": more_trending_href[i-bal].get_attribute("href"),
            "text": more_trending_text[i-bal].text,
            "time": more_trending_time[i].text
        })
    driver.quit()
    return data

async def GetPost(href:str):
    data=[]
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.get(href)
    div_with_post = driver.find_element(By.TAG_NAME,"article")
    try:
        div_with_post= driver.find_element(By.CSS_SELECTOR,"div.ssrcss-13fgpif-StreamContainer[data-testid='stream-container']")
    except Exception as e:
      pass
    
    soup= BeautifulSoup(div_with_post.get_attribute("outerHTML"),'lxml')
    post = soup.find_all("p")
    driver.quit()

    for i in post:
        remove_new_line = str(i.get_text()).replace("\n",'')
        data.append(remove_new_line)
    data_give_out = " ".join(data)
    model_response = modelname.CallModel(data_give_out)
    print(model_response)
    return {"summary":model_response.summary,"keypoints":model_response.keypoints}
