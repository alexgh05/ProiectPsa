"""
File Selector Module
Handles reading audio files from Audio_Files folder and interactive selection.
"""

import os
import sys
from pathlib import Path


def get_audio_files_folder():
    """
    Get the path to the Audio_Files folder.
    Checks for both 'Audio_Files' and 'Audio_FIles' (case variations).
    
    Returns:
        Path object to the audio files folder, or None if not found
    """
    current_dir = Path(__file__).parent
    
    # Try different case variations
    possible_names = ['Audio_Files', 'Audio_FIles', 'audio_files']
    
    for folder_name in possible_names:
        folder_path = current_dir / folder_name
        if folder_path.exists() and folder_path.is_dir():
            return folder_path
    
    return None


def list_wav_files(folder_path):
    """
    List all .wav files in the specified folder.
    
    Args:
        folder_path: Path to the folder containing audio files
        
    Returns:
        List of tuples: (index, filename_without_ext, full_path)
    """
    wav_files = []
    
    if not folder_path or not folder_path.exists():
        return wav_files
    
    # Get all .wav files
    for file_path in sorted(folder_path.glob('*.wav')):
        filename = file_path.stem  # filename without extension
        wav_files.append((len(wav_files) + 1, filename, str(file_path)))
    
    return wav_files


def display_file_list(wav_files):
    """
    Display the list of available audio files.
    
    Args:
        wav_files: List of tuples (index, filename, full_path)
    """
    if not wav_files:
        print("No .wav files found in Audio_Files folder!")
        return
    
    print("\n" + "="*70)
    print("AVAILABLE AUDIO FILES")
    print("="*70)
    print()
    
    for index, filename, _ in wav_files:
        print(f"  {index}. {filename}")
    
    print("="*70)


def select_file(wav_files, prompt_text):
    """
    Prompt user to select a file by number.
    
    Args:
        wav_files: List of tuples (index, filename, full_path)
        prompt_text: Text to display when prompting for selection
        
    Returns:
        Full path to selected file, or None if invalid selection
    """
    if not wav_files:
        return None
    
    while True:
        try:
            choice = input(f"\n{prompt_text} (1-{len(wav_files)}): ").strip()
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(wav_files):
                selected_file = wav_files[choice_num - 1][2]  # Get full path
                selected_name = wav_files[choice_num - 1][1]  # Get filename
                print(f"Selected: {selected_name}")
                return selected_file
            else:
                print(f"Please enter a number between 1 and {len(wav_files)}")
        except ValueError:
            print("Please enter a valid number")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            sys.exit(0)


def get_selected_files():
    """
    Main function to get two selected files from Audio_Files folder.
    
    Returns:
        Tuple of (file1_path, file2_path) or (None, None) if error
    """
    # Get the audio files folder
    audio_folder = get_audio_files_folder()
    
    if not audio_folder:
        print("Error: Audio_Files folder not found!")
        print("Please create an 'Audio_Files' folder and add .wav files to it.")
        return None, None
    
    # List all .wav files
    wav_files = list_wav_files(audio_folder)
    
    if not wav_files:
        print(f"Error: No .wav files found in {audio_folder}")
        return None, None
    
    if len(wav_files) < 2:
        print(f"Error: Found only {len(wav_files)} file(s). Need at least 2 files to compare.")
        return None, None
    
    # Display available files
    display_file_list(wav_files)
    
    # Select first file
    file1 = select_file(wav_files, "Select the first audio file")
    if not file1:
        return None, None
    
    # Select second file
    file2 = select_file(wav_files, "Select the second audio file")
    if not file2:
        return None, None
    
    # Check if same file selected
    if file1 == file2:
        print("\nWarning: You selected the same file twice!")
        retry = input("Do you want to select different files? (y/n): ").strip().lower()
        if retry == 'y':
            return get_selected_files()
        else:
            return None, None
    
    return file1, file2

