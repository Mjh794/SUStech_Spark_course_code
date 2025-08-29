# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import os



class PeterparkPipeline:
    def process_item(self, item, spider):

        category = item.get('title',"default")
        
        if "/" in category:
            category = category.replace("/","or")

        
        #The code block below is for dealing with filename restrictions on Windows OS
        
        invalid_dict = ["?","*","\"","/","<",">","|",".",":"," "]
        for invalid_ones in invalid_dict:
            if invalid_ones in category:
                category = category.replace(invalid_ones,"_")
       
        filename = f"{category}.txt"
                
        
        
        output_dir = 'paul_articles'
        if not os.path.exists(output_dir):
            os.mkdir(output_dir)
        
        content_list = item.get('content',"ERROR")
        with open(os.path.join(output_dir, filename), 'a', encoding='utf-8') as file:
            file.write(category + "\n")
            for para in content_list:
                file.write(para) 
            
        #with open(os.path.join(output_dir, filename), 'a', encoding='utf-8') as file:
            #file.write(item.get('content', ''))    
        return item
