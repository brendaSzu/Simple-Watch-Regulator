import numpy as np
from scipy.io import wavfile
from scipy.signal import find_peaks, butter, lfilter

# 1. Load the audio file
sample_rate, data = wavfile.read("Tag Superprofessional.wav")
if len(data.shape) > 1:
    data = data[:, 0] # Convert to mono if stereo
    
# 2. Appy a high-pass filter to remove low background rumble
def butter_highpass_filter(data, cutoff, fs, order=5):
    nyq = 0.5 * fs
    normal_cutoff = cutoff / nyq
    b, a = butter(order, normal_cutoff, btype='high', analog=False)
    y = lfilter(b, a, data)
    return y

filtered_data = butter_highpass_filter(data, cutoff=3000, fs=sample_rate)

# 3. Square the data to find energy peaks, then locate them
energy = np.square(filtered_data)

# Calculate a prominence based on the average background energy level
# rather than the single absollute maximum spike
adaptive_prominence = np.mean(energy) + (np.std(energy) * 2)
# distance forces the algorithm to wait at least ~0.08 seconds between peaks
peaks, _ = find_peaks(energy, distance=int(sample_rate * 0.08), prominence=adaptive_prominence)

# --- DIAGNOSTIC PRINT ---
# Check how many peaks the algorithm actually caught over time recorded

duration_seconds = len(data) / sample_rate
expected_peaks = int(duration_seconds * 8) # Assuming 28,800 BPH
print(f"Recording duration: {duration_seconds:.1f} seconds")
print(f"Expected Ticks: ~{expected_peaks}")
print(f"Actual Ticks Detected: {len(peaks)}")
print("--------------------------------------")

# 4. Calculate intervals in seconds
peak_times = peaks / sample_rate
intervals = np.diff(peak_times)

# filtering out missed tick gaps from known watch
valid_intervals = intervals[(intervals > 0.10) & (intervals < 0.15)]

# 5. Compare to a perfect 28,800 BPH watach (0.125s per beat)

if len(valid_intervals) > 0:
    target_interval = 0.125
    average_interval = np.mean(valid_intervals)
    error_per_beat = average_interval - target_interval
    
    seconds_per_day = (error_per_beat / target_interval) * 86400
    print(f"Your watch is REALLY running at: {seconds_per_day:+.1f}       seconds/day")
    
else:
    print("Error: Not enough valid intervals detected to calculate accuracy.")
    print("Please check your audio levels or adjust peak detection prominence.")
