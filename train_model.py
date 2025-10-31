import os
from ultralytics import YOLO
import torch

current_dir = os.path.dirname(os.path.abspath(__file__))

data_path = os.path.join(current_dir, 'data.yaml')
model = YOLO(os.path.join(current_dir, 'yolo11n.pt'))

epochs = 500
batch = 64
imgsz = 640
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

results = model.train(data = data_path, 
                      epochs = epochs, 
                      batch = batch,
                      imgsz = imgsz,
                      name = 'my_demonstrate_pink_square_train_YOLO',
                      device = device)
