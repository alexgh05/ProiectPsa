# Audio File Comparison Tool

A Python script that compares two audio files and determines their similarity based on comprehensive audio features using `librosa` and `scipy`.

## Project Structure

```
Proiect_Psa/
├── audio_comparison.py      # Main script
├── feature_extractor.py     # Audio feature extraction module
├── similarity_calculator.py # Similarity computation module
├── result_printer.py        # Results display module
├── file_selector.py         # Interactive file selection module
├── Audio_Files/            # Folder containing .wav files to compare
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Features

The tool extracts and compares the following audio features:

- **MFCC (Mel-frequency cepstral coefficients)** - Captures timbral characteristics
- **Chroma features** - Captures harmonic content
- **Spectral contrast** - Captures spectral shape
- **Tonnetz** - Captures tonal content
- **Zero crossing rate** - Captures rhythm and timbre
- **Spectral centroid** - Captures brightness
- **Spectral rolloff** - Captures frequency distribution
- **Tempo (BPM)** - Captures rhythm
- **RMS energy** - Captures loudness
- **Mel spectrogram** - Captures frequency content

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. **Place your .wav files** in the `Audio_Files` folder
2. **Run the script**:

```bash
python audio_comparison.py
```

3. **Select files interactively**: The program will:
   - Display all available .wav files from the `Audio_Files` folder
   - Number them (1, 2, 3, etc.)
   - Ask you to select the first file by entering its number
   - Ask you to select the second file by entering its number
   - Automatically compare the selected files

### Example Session

```
======================================================================
AUDIO FILE COMPARISON TOOL
======================================================================

======================================================================
AVAILABLE AUDIO FILES
======================================================================

  1. bad-guy
  2. groove-soul-acoustic-guitar-melody_80bpm_D_minor
  3. sine-wave-100hz-frequency_69bpm_G_minor
  4. sine-wave-440hz-frequency_69bpm_D_minor
======================================================================

Select the first audio file (1-4): 1
Selected: bad-guy

Select the second audio file (1-4): 2
Selected: groove-soul-acoustic-guitar-melody_80bpm_D_minor
```

## Output

The script provides:

1. **Feature-wise similarity scores** - Individual similarity scores (0.0 to 1.0) for each audio feature
2. **Overall similarity score** - Weighted average similarity across all features
3. **Visual bar charts** - ASCII bar charts for easy visualization
4. **Interpretation** - Human-readable interpretation of the similarity level
5. **Additional information** - Tempo comparison and other metadata

## Similarity Score Interpretation

- **0.9 - 1.0**: Very High Similarity - Files are likely very similar
- **0.7 - 0.9**: High Similarity - Files share many characteristics
- **0.5 - 0.7**: Moderate Similarity - Files have some common features
- **0.3 - 0.5**: Low Similarity - Files are somewhat different
- **0.0 - 0.3**: Very Low Similarity - Files are quite different

## Supported Audio Formats

The script is designed to work with **.wav files** located in the `Audio_Files` folder. The program automatically scans this folder and only displays .wav files for selection.

## Technical Details

- Uses cosine similarity and Pearson correlation for feature comparison
- Normalizes features before comparison to handle different audio levels
- Applies weighted averaging for overall similarity (more weight to timbral features like MFCC and chroma)
- Handles audio files with different sample rates automatically
- Modular architecture for easy maintenance and extension

