from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

from python_app.inference import estimate_from_image


def main() -> int:
    parser = argparse.ArgumentParser(description="Recharge x eSum - CLI runner")
    parser.add_argument("--image", required=True, help="Path to input roof image")
    parser.add_argument("--json-out", default="output.json", help="Where to write JSON output")
    parser.add_argument("--image-out", default="annotated.png", help="Where to write annotated image")

    args = parser.parse_args()

    image_path = Path(args.image)
    if not image_path.exists():
        raise SystemExit(f"Image not found: {image_path}")

    img = Image.open(image_path)
    output = estimate_from_image(img)

    Path(args.json_out).write_text(json.dumps(output.to_dict(), indent=2), encoding="utf-8")
    if output.annotated_image is not None:
        output.annotated_image.save(args.image_out)

    print(f"Wrote: {args.json_out}")
    if output.annotated_image is not None:
        print(f"Wrote: {args.image_out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
