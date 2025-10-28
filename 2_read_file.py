from hdfs import InsecureClient

client = InsecureClient('http://localhost:9870', user='hadoop')

# Read file from HDFS

with client.read('/user/hadoop/data/ai_job_market.csv', encoding='utf-8') as reader:
    data = reader.read()
print("File Content from HDFS:")
print("Printing first 290 characters of our data...")
print()
print(data[:290]) # prints first 290 characters
# print(data) # vs code characters limit
