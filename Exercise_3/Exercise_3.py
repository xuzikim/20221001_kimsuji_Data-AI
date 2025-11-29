import os
import csv
import numpy as np
from PIL import Image
import librosa                      # [수정 1] Librosa -> librosa (소문자)
import scipy.io.wavfile as wavfile  # [수정 2] 콤마(,) -> 점(.)

def create_metadata_csv():
    csv_filename = "metadata.csv"

    data = [
        ["id", "text_file", "image_file", "audio_file"],
        # [수정 3] 파일명 오타 수정: text.text.rtf -> text.txt.rtf
        ["1", "text.txt.rtf", "my_photo.jpg", "music.wav"]
    ]

    try: 
        # [수정 4] 함수명 오타 수정: openf -> open
        with open(csv_filename, "w", newline = "", encoding = "utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(data)
        print(f"File '{csv_filename}' created/updated successfully.")
    except Exception as e:
        print(f"Failed to create metadata: {e}")


def load_text_file(filepath):
    lines = []
    try:
        with open(filepath, "r", encoding="utf-8", errors='ignore') as f:
            for line in f:
                line = line.strip().lower()
                line = line.replace(",", "").replace(".", "").replace("!", "")
                if line:
                    lines.append(line)
    except Exception as e:
        print(f"Error loading text ({filepath}): {e}")
    return lines

def preprocess_image(img, desired_size=(224, 224)):
    img_resized = img.resize(desired_size)
    arr = np.array(img_resized, dtype=np.float32)
    arr /= 255.0
    return arr

def load_audio_file(file_path, sr=16000):
    try:
        audio, sample_rate = librosa.load(file_path, sr=sr)
        return audio, sample_rate
    except Exception as e:
        print(f"Error loading audio ({file_path}): {e}")
        return None, None

def extract_mfcc(audio, sr=16000, n_mfcc=13):
    if audio is None:
        return None
    mfccs = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=n_mfcc)
    return mfccs

def load_metadata_csv(csv_path):
    data = []
    if not os.path.exists(csv_path):
        print(f"[Error] File {csv_path} not found.")
        return []
        
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append(row)
    return data

def pipeline_run():
    print("Starting Data Ingestion Pipeline...")
    
    metadata = load_metadata_csv("metadata.csv")
    print(f"Loaded metadata: {len(metadata)} records.")

    text_records = []
    for item in metadata:
        text_path = item["text_file"]
        if os.path.exists(text_path):
            text_lines = load_text_file(text_path)
            text_records.append(text_lines)
            print(f" - Text loaded: {text_path}")
        else:
            print(f" [Warning] File not found: {text_path}")

    image_records = []
    for item in metadata:
        img_path = item["image_file"]
        if os.path.exists(img_path):
            try:
                img = Image.open(img_path).convert("RGB")
                arr = preprocess_image(img)
                image_records.append(arr)
                print(f" - Image loaded: {img_path}")
            except Exception as e:
                print(f" [Error] Image failed: {e}")
        else:
            print(f" [Warning] File not found: {img_path}")

    audio_records = []
    for item in metadata:
        audio_path = item["audio_file"]
        if os.path.exists(audio_path):
            audio, sr = load_audio_file(audio_path, sr=16000)
            mfcc = extract_mfcc(audio, sr)
            if mfcc is not None:
                audio_records.append(mfcc)
                print(f" - Audio loaded: {audio_path}")
        else:
            print(f" [Warning] File not found: {audio_path}")

    return text_records, image_records, audio_records

if __name__ == "__main__":
    create_metadata_csv()

    try:
        text_data, img_data, audio_data = pipeline_run()
        
        print("\n=== Processing Complete ===")
        print(f"Total Text Records: {len(text_data)}")
        print(f"Total Image Records: {len(img_data)}")
        print(f"Total Audio Records: {len(audio_data)}")
        
        if len(audio_data) > 0:
             print(f"Sample Audio Feature Shape: {audio_data[0].shape}")

    except Exception as e:
        print(f"\n[Critical Error] Pipeline failed: {e}")