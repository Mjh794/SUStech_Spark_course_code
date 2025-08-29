#!/bin/bash
#@echo off

cd ./PeterPark
output_DIR="paul_articles"  
rm -rf $output_DIR
rm -f ./spider.log
echo "Establishing SpiderBot..."
scrapy crawl paul -s LOG_FILE=spider.log
file_cnt=$(find $output_DIR -maxdepth 1 -type f | wc -l)
echo "Finished. $file_cnt articles acquired in total."




