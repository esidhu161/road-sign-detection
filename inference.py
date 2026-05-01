import cv2

def run_inference(model, img_path, output_path):
    img = cv2.imread(img_path)

    # ✅ Set confidence threshold properly
    model.conf = 0.05

    results = model(img)

    results.render()
    output_img = results.ims[0]
    cv2.imwrite(output_path, output_img)

    predictions = results.pandas().xyxy[0]

    print("=== RAW PREDICTIONS ===")
    print(predictions)

    detected = []
    for _, row in predictions.iterrows():
        detected.append({
            "label": row['name'],
            "confidence": round(row['confidence'] * 100, 2)
        })

    print("=== DETECTED LIST ===")
    print(detected)

    return detected