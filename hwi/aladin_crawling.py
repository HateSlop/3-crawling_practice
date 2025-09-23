#!/usr/bin/env python
# coding: utf-8

# ### 1. 라이브러리 임포트

# In[108]:


get_ipython().system('pip install bs4')
get_ipython().system('pip install requests')
get_ipython().system('pip install pandas')
get_ipython().system('pip install openpyxl')


# ### 2. HTML 페이지 불러오기 & 파싱

# In[109]:


from bs4 import BeautifulSoup
import requests

# 알라딘 베스트셀러
url = "https://www.aladin.co.kr/shop/common/wbest.aspx?BestType=Bestseller&BranchType=1&CID=0&page=1&cnt=1000&SortOrder=1"
response = requests.get(url)
html = response.text
soup = BeautifulSoup(html, "html.parser")
soup


# ### 3. 한 페이지 정보 추출

# In[110]:


books = soup.select(".ss_book_list")

for book in books:
    title_tag = book.select_one(".bo3")
    
    if not title_tag:
        continue

    price_tag = book.select_one(".ss_p2 em")
    star_tag = book.select_one(".star_score")
    
    #제목 링크 가격 별점
    title = title_tag.text
    link = title_tag["href"]
    price = price_tag.text    
    star_score = star_tag.text if star_tag else "별점 없음"

    print(title, link, price, star_score)


# ### 여러 페이지 크롤링

# In[111]:


data = []
for page_num in range(1, 4):  # 1~3페이지 크롤링
    url = f"https://www.aladin.co.kr/shop/common/wbest.aspx?BestType=Bestseller&BranchType=1&CID=0&page={page_num}&cnt=1000&SortOrder=1"
    response = requests.get(url)
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    books = soup.select(".ss_book_list")
    
    for book in books:
        title_tag = book.select_one(".bo3")
    
        if not title_tag:
            continue

        price_tag = book.select_one(".ss_p2 em")
        star_tag = book.select_one(".star_score")
        
        #제목 링크 가격 별점
        title = title_tag.text
        link = title_tag["href"]
        price = price_tag.text    
        star_score = star_tag.text if star_tag else "별점 없음"
            
        # 데이터를 리스트에 추가
        data.append([title, link, price, star_score])

# DataFrame으로 변환
import pandas as pd
df = pd.DataFrame(data, columns=['Title', 'Link', 'Price', 'Star Score'])
df


# ### 엑셀에 저장

# In[112]:


df.to_excel("aladin.xlsx", index=False)

