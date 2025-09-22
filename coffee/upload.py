
import os
import re
import subprocess
import boto3

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import InMemoryUploadedFile
from io import BytesIO
from datetime import datetime
from PIL import Image
from dotenv import load_dotenv


load_dotenv()

folder_path = os.getenv('CDN_BUCKET')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg','webp', 'gif', 'pdf', 'mp4', 'zip', 'doc', 'docx'}

# s3_client = boto3.client('s3', endpoint_url=os.getenv('R2_ENDPOINT_URL'),
#                          aws_access_key_id=os.getenv('R2_ACCESS_KEY'),
#                          aws_secret_access_key=os.getenv('R2_SECRET_KEY'))
s3_client = boto3.client('s3',
    endpoint_url=os.getenv('R2_ENDPOINT_URL'),
    aws_access_key_id=os.getenv('R2_ACCESS_KEY'),
    aws_secret_access_key=os.getenv('R2_SECRET_KEY'),
    region_name='auto'
)



def uploadFile(files, paths_cdn):
    print(files)
    if 'file' not in files:
        return 'File bị lỗi'

    elif 'file' in files and files['file']:
        file = files['file']
        if paths_cdn and paths_cdn != '':
            path = paths_cdn.lstrip('/')
        else:
            now = datetime.now()
            year = now.year
            month = now.month
            day = now.day
            path = f"{year}/{month}/{day}"
    else:
        return False

    # print('paths_cdn', paths_cdn)
    print('file', file)

    # Xử lý file
    if file:
        if allowed_file(file.name):
            try:
                print("Extension:", os.path.splitext(file.name)[1])
                # print("Filename:", file.name)
                cleaned_filename = remove_special_characters(file.name)
                # print("Filename:", cleaned_filename)
                file.seek(0, os.SEEK_END)
                file_length = file.tell()
                file.seek(0)
                print("Length", round((file_length / 1024 / 1024), 2))
                file_path = save_file(file, path)
                # file_path = 'media/' + file_path
                print ("file_path--->", file_path)
                print ("path link--->", f"prod_saigon_coop_2024{paths_cdn}{cleaned_filename}")
                s3_client.upload_file(file_path, os.getenv('R2_BUCKET_NAME'), f"prod_saigon_coop_2024{paths_cdn}{cleaned_filename}")
                
                print(paths_cdn, cleaned_filename, "path")
                return f'prod_saigon_coop_2024{paths_cdn}{cleaned_filename}'
            except subprocess.CalledProcessError as e:
                print("Error: ", e)
        else: 
            return True
    else:
        return False

def uploadFileResize(files, paths_cdn):
    print(files)
    if 'file' not in files:
        return 'File bị lỗi'

    elif 'file' in files and files['file']:
        file = files['file']
        if paths_cdn and paths_cdn != '':
            path = paths_cdn.lstrip('/')
        else:
            now = datetime.now()
            year = now.year
            month = now.month
            day = now.day
            path = f"{year}/{month}/{day}"
    else:
        return False

    # print('paths_cdn', paths_cdn)
    print('file', file)

    # Xử lý file
    if file:
        if allowed_file(file.name):
            try:
                print("Extension:", os.path.splitext(file.name)[1])
                # print("Filename:", file.name)
                cleaned_filename = remove_special_characters(file.name)
                # print("Filename:", cleaned_filename)
                file.seek(0, os.SEEK_END)
                file_length = file.tell()
                file.seek(0)
                print("Length", round((file_length / 1024 / 1024), 2))
                file_path = save_file(file, path)
                # file_path = 'media/' + file_path
                print ("file_path--->", file_path)
                # compress_and_resize_image(file_path, file_path)
                resize_image(file_path)
                print ("file_path after resize--->", file_path)
                print ("path link--->", f"prod_saigon_coop_2024{paths_cdn}{cleaned_filename}")
                s3_client.upload_file(file_path, os.getenv('R2_BUCKET_NAME'), f"prod_saigon_coop_2024{paths_cdn}{cleaned_filename}")
                
                print(paths_cdn, cleaned_filename, "path")
                return f'prod_saigon_coop_2024{paths_cdn}{cleaned_filename}'
            except subprocess.CalledProcessError as e:
                print("Error: ", e)
        else: 
            return True
    else:
        return False

def pathByDate():
    now = datetime.now()
    year = now.year
    month = now.month
    day = now.day
    return f"{year}/{month}/{day}"


def resize_image(file_path, size=(50, 50)):

    dir_name = os.path.dirname(file_path)
    
    if not os.path.exists(dir_name):
        print(f"Directory does not exist: {dir_name}")
    else:
        print(f"Directory already exists: {dir_name}")

    if not os.path.exists(file_path):
        print(f"1File does not exist: {file_path}")
    else:
        print(f"1File exists: {file_path}")


    try:
        print("Opening image...")

        with Image.open(file_path) as img:
            print(f"Image format: {img.format}")
            img.thumbnail(size)
            img.save(file_path)
    except Exception as e:
        print(f"Error processing file: {e}")

def remove_special_characters(filename):
    pattern = r'[^a-zA-Z0-9_.]'
    cleaned_filename = re.sub(pattern, '', filename)
    return cleaned_filename


def save_file(file, path):
    filename = file.name

    path = os.path.join('prod_saigon_coop_2024', path, "")
    print(f"Path after: {path}")
    os.makedirs(path, exist_ok=True)

    try:
        print(f"File data: {file}")
        saved_path = default_storage.save(os.path.join(path, filename), ContentFile(file.read()))
        print(f"File saved at: {saved_path}")

        if default_storage.exists(saved_path):
            print("File exists after saving.")
        else:
            print("File does not exist after saving.")

        absolute_path = default_storage.path(saved_path)
        print(f"Absolute file path: {absolute_path}")

        return absolute_path
    except Exception as e:
        print(f"Error saving image: {e}")
        return None
    
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def convert_file(file_path, content_type='image/jpeg'):
    with open(file_path, 'rb') as f:
        image = Image.open(f)
        image_io = BytesIO()
        image.save(image_io, format=image.format)
        image_io.seek(0)

        file_name = os.path.basename(file_path)
        return InMemoryUploadedFile(image_io, None, file_name, content_type, image_io.tell(), None)

def upload_editor_image(file, paths_cdn, absolute_path):
    if file:    
        cleaned_filename = remove_special_characters(os.path.basename(absolute_path))  
        print("cleaned_filename EDITOR", cleaned_filename)
        print("absolute_path EDITOR", absolute_path)
        s3_client.upload_file(absolute_path, os.getenv('R2_BUCKET_NAME'), f'prod_saigon_coop_2024/{paths_cdn}/{cleaned_filename}')
        return f'prod_saigon_coop_2024/{paths_cdn}/{cleaned_filename}'
    else:
        return False