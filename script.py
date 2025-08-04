import requests
import boto3
from datetime import datetime

# =======================
# CONFIGURATION
# =======================
GSHEET_CSV_URL = "gsheet_link_here"

AWS_ACCESS_KEY_ID = "access key here"
AWS_SECRET_ACCESS_KEY = "secreat access key here"
AWS_REGION = "us-east-1"  # or your region

S3_BUCKET = "ghseet-to-athena"
S3_KEY_PREFIX = "gsheet_data/"

DATE_PREFIX = datetime.now().strftime("year=%Y/month=%m/day=%d")

# =======================
# STEP 1: DOWNLOAD GOOGLE SHEET CSV
# =======================
response = requests.get(GSHEET_CSV_URL)
if response.status_code == 200:
    csv_data = response.content
else:
    raise Exception("❌ Failed to download Google Sheet CSV. Check sharing settings or URL.")

# =======================
# STEP 2: UPLOAD TO S3
# =======================
session = boto3.Session(
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION
)
s3 = session.client("s3")

s3_key = f"{S3_KEY_PREFIX}{DATE_PREFIX}/mysheet.csv"

s3.put_object(
    Bucket=S3_BUCKET,
    Key=s3_key,
    Body=csv_data
)

print(f"✅ Google Sheet uploaded to s3://{S3_BUCKET}/{s3_key}")
