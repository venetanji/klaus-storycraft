"""Recreate the UHD audition's title PNGs from its finishing specification."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def render(specification, font_path, output):
    cards = specification["cards"]
    if hashlib.sha256(font_path.read_bytes()).hexdigest() != cards["font"]["sha256"]:
        raise ValueError("Font differs from the accepted Cinzel revision")
    width, height = cards["dimensions"]
    y, x = np.mgrid[0:height, 0:width]
    falloff = np.clip(
        1 - ((x - width * .5) / (width * .8)) ** 2
        - ((y - height * .5) / (height * .9)) ** 2,
        0, 1,
    )
    background = np.empty((height, width, 3), dtype=np.uint8)
    for channel, (low, high) in enumerate(cards["background_channel_ranges"]):
        background[:, :, channel] = low + (high - low) * falloff
    background = Image.fromarray(background)
    output.mkdir(parents=True, exist_ok=True)

    def text(draw, value, size, center_y, spacing, color):
        font = ImageFont.truetype(str(font_path), size)
        sizes = [draw.textlength(character, font=font) for character in value]
        position = (width - sum(sizes) - spacing * (len(value) - 1)) / 2
        box = draw.textbbox((0, 0), value, font=font)
        baseline = center_y - (box[3] - box[1]) / 2 - box[1]
        for character, advance in zip(value, sizes):
            draw.text((position, baseline), character, font=font, fill=tuple(color))
            position += advance + spacing

    for card in cards["items"]:
        image = background.copy()
        draw = ImageDraw.Draw(image)
        text(draw, card["title"], card["title_size"], 1040, 20, [207, 185, 137])
        if card["subtitle"]:
            text(draw, card["subtitle"], 57, 1260, 15, [147, 154, 150])
        draw.line((width // 2 - 120, 1390, width // 2 + 120, 1390),
                  fill=(82, 86, 77), width=2)
        path = output / (card["id"] + ".png")
        if path.exists():
            raise FileExistsError(f"Use a fresh output directory: {path}")
        image.save(path)
        print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("specification", type=Path)
    parser.add_argument("font", type=Path)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    render(json.loads(arguments.specification.read_text()), arguments.font,
           arguments.output)
