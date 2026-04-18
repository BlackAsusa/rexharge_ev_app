from __future__ import annotations

from typing import Any, Dict, Optional, Tuple

from PIL import Image

from python_app.model import EstimationOutput, SolarEstimationModel


_MODEL: Optional[SolarEstimationModel] = None


def get_model() -> SolarEstimationModel:
    global _MODEL
    if _MODEL is None:
        _MODEL = SolarEstimationModel()
    return _MODEL


def estimate_from_image(roof_image: Image.Image) -> EstimationOutput:
    return get_model().predict(roof_image)


def estimate_for_ui(roof_image: Optional[Image.Image]) -> Tuple[Optional[Image.Image], Dict[str, Any]]:
    if roof_image is None:
        return None, {"error": "Please upload a roof image first."}

    output = estimate_from_image(roof_image)
    return output.annotated_image, output.to_dict()
