# Text Simplifier API

## Overview

FastAPI backend that extracts text from images using local Tesseract OCR and paraphrases the text using an external AI API.

## Tech Stack

* FastAPI
* Tesseract OCR (Local)
* OpenAI API
* Python

## Setup

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run server

```
uvicorn main:app --reload
```

### 3. Open API docs

```
http://127.0.0.1:8000/docs
```

## API Endpoint

### POST /api/process

Upload image file (jpg/png).

Response:

```json
{
  "success": true,
  "original_text": "...",
  "paraphrased_text": "...",
  "processing_time": "2.3s"
}
```

## Example cURL

```
curl -X POST http://localhost:8000/api/process -F "image=@image.jpg"
```

## Features

* Local OCR using Tesseract
* External API paraphrasing
* Error handling
* File validation (max 5MB)
* Health endpoint

## Notes

If external API quota is exceeded, fallback paraphrasing is used.
