import cv2
import torch
import streamlit as st
import numpy as np

print("OpenCV:", cv2.__version__)
print("Torch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("NumPy:", np.__version__)
print("Environment ready 🚀")