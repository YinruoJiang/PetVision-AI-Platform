import torch
from PIL import Image
from torchvision import transforms
import timm

MODEL_PATH = "models/best_gcvit_tiny_oxford_12_breed.pth"
MODEL_NAME = "GCViT-Tiny"
MODEL_VERSION = "oxford-12-breed-v1"

class_names = [
    "Abyssinian",
    "Bengal",
    "Birman",
    "Bombay",
    "British_Shorthair",
    "Egyptian Mau",
    "Maine Coon",
    "Persian",
    "Ragdoll",
    "Russian Blue",
    "Siamese",
    "Sphynx",
]

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = None

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def load_model():
    global model

    if model is not None:
        return model

    model = timm.create_model(
        "gcvit_tiny",
        pretrained=False,
        num_classes=len(class_names)
    )

    checkpoint = torch.load(MODEL_PATH, map_location=device)

    model.load_state_dict(checkpoint["model_state_dict"])

    model.to(device)
    model.eval()

    return model


def predict_cat_breed(image_path: str) -> dict:
    loaded_model = load_model()

    image = Image.open(image_path).convert("RGB")
    input_tensor = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = loaded_model(input_tensor)
        probabilities = torch.softmax(outputs, dim=1)

    top_probs, top_indices = torch.topk(probabilities, k=3, dim=1)

    top_3_predictions = []
    for prob, idx in zip(top_probs[0], top_indices[0]):
        top_3_predictions.append({
            "breed": class_names[idx.item()],
            "confidence": float(f"{prob.item():.4f}")
        })

    
    return {
        "predicted_breed": top_3_predictions[0]["breed"],
        "confidence": top_3_predictions[0]["confidence"],
        "top_3_predictions": top_3_predictions,
        "model_name": MODEL_NAME,
        "model_version": MODEL_VERSION
    }