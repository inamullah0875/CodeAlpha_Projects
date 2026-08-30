#======================================
# Task Automation with Python Scripts
#======================================
"""
Concepts used: os, shutil, re, requests, file handling

This script implements all three suggested automation ideas.
Run it and pick which task to perform from the menu.
"""

import os
import shutil
import re
import requests


# ---------------------------------------------------------
# 1. Move all .jpg files from a folder to a new folder
# ---------------------------------------------------------
def move_jpg_files(source_folder, destination_folder):
    """
    Scans source_folder for .jpg files and moves them into
    destination_folder (creating it if it doesn't exist).
    """
    if not os.path.isdir(source_folder):
        print(f"Source folder not found: {source_folder}")
        return

    os.makedirs(destination_folder, exist_ok=True)

    moved_count = 0
    for filename in os.listdir(source_folder):
        if filename.lower().endswith(".jpg"):
            src_path = os.path.join(source_folder, filename)
            dst_path = os.path.join(destination_folder, filename)
            shutil.move(src_path, dst_path)
            print(f"Moved: {filename}")
            moved_count += 1

    print(f"\nDone. {moved_count} .jpg file(s) moved to '{destination_folder}'.")


# ---------------------------------------------------------
# 2. Extract all email addresses from a .txt file
# ---------------------------------------------------------
def extract_emails(input_txt_path, output_txt_path):
    """
    Reads input_txt_path, finds all email addresses using
    a regex pattern, and writes the unique results (one per
    line) to output_txt_path.
    """
    if not os.path.isfile(input_txt_path):
        print(f"Input file not found: {input_txt_path}")
        return

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    with open(input_txt_path, "r", encoding="utf-8") as infile:
        content = infile.read()

    found_emails = re.findall(email_pattern, content)
    unique_emails = sorted(set(found_emails))

    with open(output_txt_path, "w", encoding="utf-8") as outfile:
        for email in unique_emails:
            outfile.write(email + "\n")

    print(f"Found {len(unique_emails)} unique email address(es).")
    print(f"Saved to '{output_txt_path}'.")


# ---------------------------------------------------------
# 3. Scrape the title of a fixed webpage and save it
# ---------------------------------------------------------
def scrape_page_title(url, output_txt_path):
    """
    Fetches the given url, extracts the <title> tag content
    using regex, and appends "url -> title" to output_txt_path.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Failed to fetch the page: {e}")
        return

    match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
    title = match.group(1).strip() if match else "Title not found"

    with open(output_txt_path, "a", encoding="utf-8") as outfile:
        outfile.write(f"{url} -> {title}\n")

    print(f"Title found: {title}")
    print(f"Saved to '{output_txt_path}'.")


# ---------------------------------------------------------
# Menu / entry point
# ---------------------------------------------------------
def main():
    print("Task Automation Menu")
    print("1. Move all .jpg files from a folder to a new folder")
    print("2. Extract email addresses from a .txt file")
    print("3. Scrape the title of a webpage and save it")
    print("4. Exit")

    choice = input("\nChoose an option (1-4): ").strip()

    if choice == "1":
        source = input("Source folder path: ").strip()
        destination = input("Destination folder path: ").strip()
        move_jpg_files(source, destination)

    elif choice == "2":
        input_file = input("Path to input .txt file: ").strip()
        output_file = input("Path to save extracted emails (e.g. emails.txt): ").strip()
        extract_emails(input_file, output_file)

    elif choice == "3":
        url = input("Webpage URL: ").strip()
        output_file = input("Path to save the title (e.g. titles.txt): ").strip()
        scrape_page_title(url, output_file)

    elif choice == "4":
        print("Goodbye!")

    else:
        print("Invalid choice. Please run the script again and choose 1-4.")


if __name__ == "__main__":
    main()
