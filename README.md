# Watch Regulator (Acoustic Timegrapher)

A Python-based digital timegrapher that measures the accuracy of mechanical watches. By analyzing audio recordings of a watch's ticks, this script calculates the beat rate, error, and timing deviation in seconds per day.

---

## 🚀 Features

* **Audio Signal Processing:** Peak detection filters out ambient noise to isolate the distinct "tick-tock" pallet fork strikes.
* **Precision Calibration:** Computes precise beat intervals using high-performance scientific libraries.
* **Timegrapher Metrics:** Calculates standard mechanical watch metrics, including:
    * **Beat Rate / BPH** (Beats Per Hour)
    * **Rate Deviation** (Seconds per day fast/slow)
    * **Beat Error** (Millisecond asymmetry between the "tick" and the "tock")

---

## 🛠️ Tech Stack & Libraries

* **Python 3.x**
* **NumPy / SciPy:** For advanced digital signal processing, peak finding, and array manipulation.
* **WAV Engine:** Handles raw audio file parsing.

---

## 📋 Prerequisites & Installation

### 1. Clone the Repository
```bash
git clone [https://github.com/brendaSzu/watch-regulator.git](https://github.com/brendaSzu/watch-regulator.git)
cd watch-regulator
```

## 2. Set Up a Virtual Environment
```
# Create a virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/
```
## 3. Install Dependencies
```
pip install mumpy scipy
```
## Usage

1. Record your mechanical watch ticking using a clean microphone (a headset mic placed directly against the watch crystal or caseback works best).

2. Save the recording as a .wav file.

3. Place the audio file in the project directory and run the analyzer:

```
python regulator.py --file path_to_your_recording.wav
```
## How it works
Mechanical watches tick at specific frequencies—most commonly 18,000, 21,600, or 28,800 beats per hour. Each "tick" consists of rapid mechanical impacts (the roller jewel hitting the pallet fork, and the pallet stones locking/unlocking the escape wheel).

This script analyzes the .wav file waveform, applies threshold filtering to isolate these impact spikes, and measures the exact time delta between consecutive peaks. By comparing the measured intervals against theoretical perfect intervals, it determines precisely how much time the movement gains or loses.

## Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute to signal filtering improvements or UI development.
## License
This project is open-source and available under the MIT license.