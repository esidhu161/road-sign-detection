import os
import xml.etree.ElementTree as ET

# Convert bounding box format (VOC → YOLO)
def convert_box(size, box):
    dw = 1.0 / size[0]
    dh = 1.0 / size[1]

    x_center = (box[0] + box[1]) / 2.0
    y_center = (box[2] + box[3]) / 2.0

    width = box[1] - box[0]
    height = box[3] - box[2]

    x_center *= dw
    y_center *= dh
    width *= dw
    height *= dh

    return (x_center, y_center, width, height)


def convert_voc_to_yolo():
    labels_path = './data/labels'

    classes = ['trafficlight', 'speedlimit', 'crosswalk', 'stop']

    for file in os.listdir(labels_path):
        if not file.endswith('.xml'):
            continue

        xml_file = os.path.join(labels_path, file)
        tree = ET.parse(xml_file)
        root = tree.getroot()

        size = root.find('size')
        w = int(size.find('width').text)
        h = int(size.find('height').text)

        txt_filename = file.replace('.xml', '.txt')
        txt_path = os.path.join(labels_path, txt_filename)

        with open(txt_path, 'w') as txt_file:
            for obj in root.iter('object'):
                cls = obj.find('name').text

                if cls not in classes:
                    continue

                difficult = obj.find('difficult')
                if difficult is not None and int(difficult.text) == 1:
                    continue

                cls_id = classes.index(cls)

                xmlbox = obj.find('bndbox')
                xmin = float(xmlbox.find('xmin').text)
                xmax = float(xmlbox.find('xmax').text)
                ymin = float(xmlbox.find('ymin').text)
                ymax = float(xmlbox.find('ymax').text)

                bbox = convert_box((w, h), (xmin, xmax, ymin, ymax))

                txt_file.write(f"{cls_id} {' '.join(map(str, bbox))}\n")


if __name__ == "__main__":
    print("Converting VOC annotations to YOLO format...")
    convert_voc_to_yolo()
    print("✅ Conversion complete!")


    