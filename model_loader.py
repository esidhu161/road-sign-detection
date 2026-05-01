import torch

def load_model():
    model = torch.hub.load(
        'ultralytics/yolov5',
        'custom',
        path='yolov5/runs/train/exp/weights/best.pt',
        force_reload=True
    )
    return model

    