#!/usr/bin/env python3
"""
Push files to GitHub repository using GitHub API
"""
import os
import base64
import json
from pathlib import Path
import urllib.request
import urllib.error

# Configuration
REPO_URL = "https://github.com/Mr-professor-30/port-scanner-using-python.git"
OWNER = "Mr-professor-30"
REPO = "port-scanner-using-python"
BRANCH = "main"

# Files to exclude
EXCLUDE_FILES = {'.git', '__pycache__', '.pyc', '.egg-info', 'push_to_github.py', '.DS_Store'}

def get_token():
    """Get GitHub token from user"""
    token = input("Enter your GitHub Personal Access Token: ").strip()
    if not token:
        print("Error: Token is required")
        return None
    return token

def get_file_sha(headers, path):
    """Get SHA of existing file"""
    url = f"https://api.github.com/repos/{OWNER}/{REPO}/contents/{path}"
    req = urllib.request.Request(url, headers=headers)
    try:
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode())
        return data.get('sha')
    except urllib.error.HTTPError:
        return None

def push_file(headers, file_path, content, commit_message):
    """Push a single file to GitHub"""
    relative_path = str(file_path).replace("\\", "/")
    relative_path = relative_path.split("Port Scanner (Python)/")[-1]
    
    url = f"https://api.github.com/repos/{OWNER}/{REPO}/contents/{relative_path}"
    
    # Get existing SHA if file exists
    existing_sha = get_file_sha(headers, relative_path)
    
    # Encode content to base64
    encoded_content = base64.b64encode(content.encode()).decode()
    
    data = {
        "message": commit_message,
        "content": encoded_content,
        "branch": BRANCH
    }
    
    if existing_sha:
        data["sha"] = existing_sha
    
    data_json = json.dumps(data).encode()
    req = urllib.request.Request(url, data=data_json, headers=headers, method='PUT')
    try:
        response = urllib.request.urlopen(req)
        return response.status in [200, 201]
    except urllib.error.HTTPError as e:
        return e.code in [200, 201]

def main():
    token = get_token()
    if not token:
        return False
    
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    # Verify repo access
    verify_url = f"https://api.github.com/repos/{OWNER}/{REPO}"
    req = urllib.request.Request(verify_url, headers=headers)
    try:
        response = urllib.request.urlopen(req)
        print(f"✓ Repository access verified")
    except urllib.error.HTTPError as e:
        print(f"Error: Cannot access repository. Status: {e.code}")
        print(e.read().decode())
        return False
    
    # Get current directory
    current_dir = Path.cwd()
    print(f"✓ Pushing files from: {current_dir}")
    
    # Push all files
    pushed_count = 0
    failed_count = 0
    
    for file_path in current_dir.rglob("*"):
        if not file_path.is_file():
            continue
        
        # Check if file should be excluded
        file_name = file_path.name
        if any(exclude in str(file_path) for exclude in EXCLUDE_FILES):
            continue
        
        # Skip if in .git directory
        if ".git" in file_path.parts:
            continue
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            relative_path = str(file_path.relative_to(current_dir)).replace("\\", "/")
            
            if push_file(headers, file_path, content, f"Add {file_name}"):
                print(f"  ✓ {relative_path}")
                pushed_count += 1
            else:
                print(f"  ✗ {relative_path} (failed)")
                failed_count += 1
        except Exception as e:
            print(f"  ✗ {relative_path}: {str(e)}")
            failed_count += 1
    
    print(f"\n✓ Push complete: {pushed_count} files pushed, {failed_count} failed")
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
