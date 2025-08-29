import scrapy
from bs4 import BeautifulSoup
from ..items import PeterparkItem
import requests


class PaulSpider(scrapy.Spider):
    name = "paul"
    allowed_domains = ["paulgraham.com"]
    start_urls = ["https://paulgraham.com/articles.html"]

    def parse(self, response):
        # except for first three and last RSS one
        for selector in response.xpath('//font/a')[3:-1]:

            href = selector.xpath('@href').get()
            if href == "https://sep.turbifycdn.com/ty/cdn/paulgraham/acl1.txt?t=1712593590&":
                response_new = requests.get(href)
                #soup = BeautifulSoup(response_new.text,'html.parser')
                article = PeterparkItem()
                article["title"] = "Chapter 1 of Ansi Common Lisp"
                article["content"] =  ["\n\n" , response_new.text]
                yield article
            elif href == "https://sep.turbifycdn.com/ty/cdn/paulgraham/acl2.txt?t=1712593590&":
                response_new = requests.get(href)

                article = PeterparkItem()
                article["title"] = "Chapter 2 of Ansi Common Lisp"
                article["content"] =  ["\n\n" , response_new.text]
                yield article
            else:
                url = response.urljoin(href)
                yield scrapy.Request(url, callback=self.parse_article)

    def parse_article(self,response):
        article = PeterparkItem()
        soup = BeautifulSoup(response.text,'html.parser')
        title = soup.title.text.strip()
        if len(response.xpath("//p/text()").getall()) == 0:
            paragraphs = soup.find_all('font')
        else:
            paragraphs = soup.find_all('p')
        content = []
        for p in paragraphs:
                  for br in p.find_all("br"):
                      if len(br.contents) == 0:
                         #Notice that some find_all(<br>) labels are incorrectly parsed as a whole paragraph , check its length to transform the correct labels
                         br.replace_with("\n")
                  text = p.get_text()  
                  content.append(text)
        article["content"] = content
        article["title"] = title
        
        yield article

    
         
         
        
        