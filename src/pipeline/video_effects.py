import numpy as np
from moviepy.editor import ImageClip


def zoom_suave(clip, max_zoom: float = 1.05):
    """
    Aplica um zoom progressivo suave (estilo Ken Burns).
    """
    def aplicar_zoom(get_frame, t):
        duration = clip.duration if clip.duration else 1.0
        zoom = 1 + (max_zoom - 1) * (t / duration)

        frame = get_frame(t)
        h, w = frame.shape[:2]

        nw, nh = int(w / zoom), int(h / zoom)
        x1, y1 = (w - nw) // 2, (h - nh) // 2

        cropped = frame[y1:y1+nh, x1:x1+nw]
        return np.array(ImageClip(cropped).resize((w, h)).get_frame(0))

    return clip.fl(aplicar_zoom)
