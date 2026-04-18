from __future__ import annotations

from PIL import Image

from python_app.inference import estimate_from_image


def test_estimate_smoke() -> None:
    img = Image.new("RGB", (64, 64), color=(128, 128, 128))
    out = estimate_from_image(img)

    assert out.estimated_kw > 0
    assert 0 <= out.confidence <= 1
    assert out.annotated_image is not None
