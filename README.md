# Real-Time Sign Language Detection

## Prerequisites
- Python 3.12 or higher

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install -r real_time_sign_language/requirements.txt
```

## Usage

Follow these steps to run the application:

### 1. Collect Data
Run this script to capture hand gestures for the dataset.
```bash
python real_time_sign_language/collect_data.py
```
> **Note:** Press 'Q' to save the captured images!

### 2. Build Dataset
Process the collected data into a format suitable for training.
```bash
python real_time_sign_language/dataset_builder.py
```

### 3. Train Model
Train the machine learning model using the built dataset.
```bash
python real_time_sign_language/train_model.py
```

### 4. Run Application
Start the real-time detection application.
```bash
python real_time_sign_language/main.py
```
"# realTimeSignLanguageTranslator" 
