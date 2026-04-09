import pandas as pd
import cassandra
import re
import os
import glob
import numpy as np
import json
import csv

# checking current working directory
print(f"Current Working directory : {os.getcwd()}")

# get current folder and subfolder event data
filepath = os.getcwd() + '/data'

# create a list of files and collect each filepath
for root, dirs, files in os.walk(filepath):
    file_path_list = glob.glob(os.path.join(root, '*'))
    print(file_path_list)
    
# Process the files to create the data file csv that will be used for Apache Cassandra
# Khởi tạo một danh sách rỗng các hàng sẽ tạo ra từ mỗi tệp
full_data_rows_list = []
for f in file_path_list:
    # Read csv
    with open(f, 'r', encoding= 'utf8', newline='') as csvfile:
        csvreader = csv.reader(csvfile)
        next(csvreader)

    # trích xuất từng hàng dữ liệu và nối chúng lại với nhau
        for line in csvreader:
            full_data_rows_list.append(line)

print(f"Total rows: {len(full_data_rows_list)}")
print(f"Sample data: \n {full_data_rows_list[:5]}")

# Creating a smaller event data csv call event_datafile_full csv insert data into
# Apache Cassandra tables
csv.register_dialect('myDialect', quoting=csv.QUOTE_ALL, skipinitialspace=True)

with open('event_datafile_new.csv', 'w', encoding='utf8', newline='') as f:
    writer = csv.writer(f, dialect='myDialect')
    writer.writerow(['artist', 'firstName','gender', 'itemInSession', 'lastName','length',
                     'level', 'location', 'sessionId', 'song','userId'])
    for row in full_data_rows_list:
        if (row[0] == ''):
            continue
        writer.writerow((row[0], row[2], row[3], row[4], row[5], row[6], row[7], row[8], row[12], row[13], row[16]))   
         
# checking the number of rows in new event csv file
with open('event_datafile_new.csv', 'r', encoding='utf8') as f:
    print(sum(1 for line in f))