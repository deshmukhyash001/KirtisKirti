import os
import psutil
import sys
import numpy as np

print(sys.getsizeof(np.int8(12)))


process = psutil.Process(os.getpid())

memory_mb = process.memory_info().rss / 1024 / 1024


print(f"Memory Used: {memory_mb:.2f} MB")