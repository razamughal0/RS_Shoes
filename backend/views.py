from django.shortcuts import render
from django.http import HttpResponse
import os
from django.conf import settings
from pathlib import Path

def index(request):
    """Serve the frontend index.html file"""
    # BASE_DIR points to project root (F:\RS shoes 1)
    index_path = settings.BASE_DIR / 'index.html'
    
    if not index_path.exists():
        # Try alternative path
        alt_path = Path(__file__).resolve().parent.parent / 'index.html'
        if alt_path.exists():
            index_path = alt_path
        else:
            error_msg = f"index.html not found at: {settings.BASE_DIR / 'index.html'}"
            return HttpResponse(error_msg, status=404)
    
    try:
        with open(index_path, 'r', encoding='utf-8') as f:
            content = f.read()
            return HttpResponse(content, content_type='text/html')
    except Exception as e:
        return HttpResponse(f"Error loading index.html: {str(e)}", status=500)
