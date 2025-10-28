from hdfs import InsecureClient
# Connect to HDFS
client = InsecureClient('http://localhost:9870', user='hadoop')
print("Successfully connected to HDFS with 'hdfs' library.")

# Upload the file from local system (D: drive) to HDFS
client.upload('/user/hadoop/data', 'D:/ai_job_market.csv')
print("File successfully uploaded to HDFS!")

# # Delete the file from HDFS directory
# client.delete('/user/hadoop/data/ai_job_market.csv')
# print("File deleted successfully from HDFS")