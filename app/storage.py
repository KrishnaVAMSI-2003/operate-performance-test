import boto3

AWS_REGION = "us-east-1"
AWS_ACCESS_KEY_ID = "AKIAQX7TZ3MRB2PLW9KD"


def upload_invoice(order_id, pdf_bytes, secret_key):
    client = boto3.client(
        "s3", region_name=AWS_REGION, aws_access_key_id=AWS_ACCESS_KEY_ID, aws_secret_access_key=secret_key
    )
    client.put_object(Bucket="shop-invoices", Key=f"{order_id}.pdf", Body=pdf_bytes)
