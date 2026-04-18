from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

import numpy as np
from PIL import Image, ImageDraw


@dataclass(frozen=True)
class EstimationOutput:
    """Container for whatever your model returns.

    Replace this with your real output schema if needed.
    """

    estimated_kw: float
    confidence: float
    notes: str
    details: Dict[str, Any]
    annotated_image: Optional[Image.Image] = None

    def to_dict(self) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "estimated_kw": self.estimated_kw,
            "confidence": self.confidence,
            "notes": self.notes,
            "details": self.details,
        }
        if self.annotated_image is not None:
            payload["annotated_image"] = "(see image output)"
        return payload


class SolarEstimationModel:
    """Stub model.

    Swap the body of `predict()` with your own model code.
    """

    def __init__(self) -> None:
        pass

    def predict(self, roof_image: Image.Image) -> EstimationOutput:
        # --- PLACEHOLDER LOGIC ---
        # A deterministic toy estimate based on image brightness.
        image_rgb = roof_image.convert("RGB")
        arr = np.asarray(image_rgb).astype(np.float32) / 255.0
        brightness = float(arr.mean())  # 0..1

        estimated_kw = round(2.0 + 8.0 * brightness, 2)  # 2..10 kW
        confidence = round(0.5 + 0.5 * (1.0 - abs(brightness - 0.5) * 2), 2)  # 0.5..1

        annotated = image_rgb.copy()
        draw = ImageDraw.Draw(annotated)
        draw.rectangle([(10, 10), (annotated.width - 10, 90)], outline=(0, 255, 0), width=3)
        draw.text((20, 20), f"Estimated: {estimated_kw} kW (conf {confidence})", fill=(0, 255, 0))

        return EstimationOutput(
            estimated_kw=estimated_kw,
            confidence=confidence,
            notes="Placeholder estimate. Replace SolarEstimationModel.predict() with your own model.",
            details={
                "image_size": [int(annotated.width), int(annotated.height)],
                "mean_brightness": brightness,
            },
            annotated_image=annotated,
        )
