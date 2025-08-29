#!/bin/bash

cd ./career_suggestions/
OUTER_DIR="../"  
  
find . -maxdepth 1 -type f -name "*.parquet" | while read -r file; do  
    filename=$(basename "$file")  
    new_filename="career_suggestions.parquet"  
    path="${OUTER_DIR}${new_filename}"  
    mv "$file" "$path"  
    echo "Target file:career_suggestions.parquet created."  
done