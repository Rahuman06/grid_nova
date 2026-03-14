import json
import urllib.request
import urllib.parse
import mimetypes

base_url = 'http://127.0.0.1:9002'

print("1. Testing initial GET /predict")
req1 = urllib.request.Request(f"{base_url}/predict")
with urllib.request.urlopen(req1) as response:
    initial_demand = json.loads(response.read().decode())['summary']['total_demand']
print(f"Initial Demand: {initial_demand}")

print("\n2. Uploading dataset")
import io

# We need to do a multipart/form-data upload using standard library
boundary = 'wL36Yn8afVp8Ag7AmP8qZ0SA4n1v9T'
body = bytearray()
with open('sample_dataset.csv', 'rb') as f:
    file_bytes = f.read()

body.extend(f'--{boundary}\r\n'.encode('utf-8'))
body.extend(b'Content-Disposition: form-data; name="file"; filename="sample_dataset.csv"\r\n')
body.extend(b'Content-Type: text/csv\r\n\r\n')
body.extend(file_bytes)
body.extend(f'\r\n--{boundary}--\r\n'.encode('utf-8'))

req2 = urllib.request.Request(f"{base_url}/upload-dataset", data=body, method="POST")
req2.add_header('Content-Type', f'multipart/form-data; boundary={boundary}')
req2.add_header('Content-Length', str(len(body)))

with urllib.request.urlopen(req2) as response:
    uploaded_demand = json.loads(response.read().decode())['summary']['total_demand']
print(f"Uploaded Demand: {uploaded_demand}")

print("\n3. Testing subsequent GET /predict")
req3 = urllib.request.Request(f"{base_url}/predict")
with urllib.request.urlopen(req3) as response:
    subsequent_demand = json.loads(response.read().decode())['summary']['total_demand']
with open("test_output.log", "w") as f:
    f.write(f"Initial Demand: {initial_demand}\n")
    f.write(f"Uploaded Demand: {uploaded_demand}\n")
    f.write(f"Subsequent Demand: {subsequent_demand}\n")
    if uploaded_demand == subsequent_demand:
        f.write("SUCCESS: Dataset results persisted exactly!\n")
    else:
        f.write("WARNING: Dataset results did not match exactly, maybe precision issue?\n")

