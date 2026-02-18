from PIL import Image, ImageOps
import numpy as np

def normalizar_imagem_para_rgb(img_path: str) -> bool:
    """
    Garante que a imagem esteja em RGB (8 bits).
    """
    try:
        img = Image.open(img_path)
        if img.mode != "RGB":
            img = img.convert("RGB")
        arr = np.array(img, dtype=np.uint8)
        Image.fromarray(arr).save(img_path, "JPEG", quality=95)
        return True
    except Exception:
        return False


def ajustar_imagem_para_1920x1080(img_path: str):
    """
    Redimensiona imagem para 1920x1080 mantendo proporção.
    """
    img = Image.open(img_path).convert("RGB")
    target = (1920, 1080)
    img_final = ImageOps.pad(img, target, color=(0, 0, 0))
    img_final.save(img_path, "JPEG", quality=95)
