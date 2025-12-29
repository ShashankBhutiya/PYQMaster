# PDF OCR Tool - Enhanced

A powerful PDF text extraction tool using OCR (Optical Character Recognition) with a modern GUI interface.

## Features

✨ **Enhanced Features:**
- Extract text from scanned PDFs using OCR
- Process single or multiple pages
- Real-time progress tracking
- Save extracted text to file
- Modern, colorful UI
- No Poppler dependency required!

## Requirements

### Python Libraries (Auto-installed)
- `pymupdf` - PDF handling
- `pytesseract` - OCR wrapper
- `Pillow` - Image processing

### External Dependencies
You need to install **Tesseract OCR** manually:

1. **Download Tesseract:**
   - Windows: https://github.com/UB-Mannheim/tesseract/wiki
   - Download and run the installer

2. **Installation Path:**
   - Default: `C:\Program Files\Tesseract-OCR\tesseract.exe`
   - If installed elsewhere, update line 11 in `Question_extractor.py`

## Installation

1. Install Python libraries:
```bash
pip install -r requirements.txt
```

2. Install Tesseract OCR (see above)

3. Run the application:
```bash
python Question_extractor.py
```

## Usage

1. Click "Select PDF File" to choose your PDF
2. Enter page range:
   - Start Page: First page to process
   - End Page: Last page (leave empty to process all pages)
3. Click "Extract Text" to start OCR
4. Wait for processing (progress shown)
5. Click "Save to File" to export the extracted text

## Improvements Over Previous Version

### ✅ What Changed:
- **Replaced pdf2image with PyMuPDF** - No more Poppler dependency!
- **Better PDF handling** - Direct PDF to image conversion
- **Higher quality OCR** - 2x resolution for better text recognition
- **Progress tracking** - See which page is being processed
- **Save functionality** - Export extracted text to file
- **Enhanced UI** - Colorful buttons and better layout
- **Better error handling** - More informative error messages

### 🚀 Performance:
- Faster processing (no external Poppler calls)
- Better OCR accuracy (higher resolution images)
- More reliable (fewer dependencies)

## Troubleshooting

### "Tesseract not found" error:
- Make sure Tesseract is installed
- Update the path in line 11 of `Question_extractor.py`

### Poor OCR quality:
- Ensure PDF has good image quality
- Try adjusting the zoom factor in line 104 (currently 2.0)

### Out of memory:
- Process fewer pages at once
- Reduce zoom factor for lower memory usage

## License

Free to use and modify.
