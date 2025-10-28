from hdfs import InsecureClient
from collections import defaultdict
# defaultdict -> Very handy when grouping or counting items like in MapReduce.
import re
# re module (regular expressions)

client = InsecureClient('http://localhost:9870', user='hadoop')

with client.read('/user/hadoop/data/ai_job_market.csv', encoding='utf-8') as reader:
    text = reader.read()

# Mapper phase - split words, clean, emit (word, 1)
def mapper(text):
    words = re.split(r'\W+', text)  # split by non-word characters
    words = re.split(r'[^A-Za-z+]',text)
    mapped = [(word.lower(), 1) for word in words if word]  # skip empty strings
    return mapped

mapped_data = mapper(text)

# Shuffle & Sort - group by word
shuffle_data = defaultdict(list)
for word, count in mapped_data:
    shuffle_data[word].append(count)

# Reducer phase - sum counts for each word
def reducer(shuffled):
    reduced_output = {word: sum(counts) for word, counts in shuffled.items()}
    return reduced_output

reduced_data = reducer(shuffle_data)

# Display word counts
print("=== Word Count Result ===")
for word, count in sorted(reduced_data.items()):
    print(f"{word}: {count}")

# Calculate total number of words
# total_words = sum(reduced_data.values())
# print("\n=== Summary ===")
# print(f"Total number of words in file: {total_words}")

# Write output to HDFS
hdfs_output_path = '/user/hadoop/data/ai_job_market_word_count_result.csv'
with client.write(hdfs_output_path, encoding='utf-8', overwrite=True) as writer:
    for word, count in sorted(reduced_data.items()):
        writer.write(f"{word}: {count}\n")

print(f"Word count results written to {hdfs_output_path}")
