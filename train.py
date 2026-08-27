import torch
import time

print(f"PyTorch {torch.__version__}")
print(f"GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'}")
print("Training started...")

epoch = 0
while True:
    epoch += 1
    print(f"Epoch {epoch} running...")
    time.sleep(10)