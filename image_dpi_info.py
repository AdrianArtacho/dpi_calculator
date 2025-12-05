#!/usr/bin/env python3
import argparse
from pathlib import Path
from PIL import Image

def cm_to_inches(cm: float) -> float:
    return cm / 2.54

def main():
    parser = argparse.ArgumentParser(
        description="Inspect image DPI and print-size information."
    )
    parser.add_argument("image", type=str, help="Path to the image file")
    parser.add_argument(
        "--target-width-cm",
        type=float,
        default=None,
        help="Desired print width in centimetres (optional, e.g. book layout width)",
    )
    parser.add_argument(
        "--target-height-cm",
        type=float,
        default=None,
        help=("Desired print height in centimetres (optional). "
              "If omitted but width is given, height is inferred "
              "from the image aspect ratio."),
    )
    parser.add_argument(
        "--dpi",
        type=float,
        default=300.0,
        help="Target DPI (default: 300)",
    )

    args = parser.parse_args()
    image_path = Path(args.image)

    if not image_path.is_file():
        print(f"Error: file not found: {image_path}")
        return

    with Image.open(image_path) as img:
        width_px, height_px = img.size
        info = img.info

        print(f"File:   {image_path}")
        print(f"Size:   {width_px} x {height_px} px")

        embedded_dpi = info.get("dpi")
        if embedded_dpi:
            if isinstance(embedded_dpi, tuple):
                x_dpi, y_dpi = embedded_dpi
            else:
                x_dpi = y_dpi = embedded_dpi
            print(f"Embedded DPI: {x_dpi:.2f} x {y_dpi:.2f} dpi")
        else:
            print("Embedded DPI: not found in metadata")

        target_dpi = args.dpi
        max_width_in = width_px / target_dpi
        max_height_in = height_px / target_dpi
        print(f"\nAt {target_dpi:.0f} dpi, maximum print size:")
        print(f"  {max_width_in*2.54:.2f} cm x {max_height_in*2.54:.2f} cm")

        # ---- book-layout scenario ----
        if args.target_width_cm is not None:
            # derive height from aspect ratio if not supplied
            if args.target_height_cm is None:
                aspect = height_px / width_px
                target_height_cm = args.target_width_cm * aspect
                auto_height = True
            else:
                target_height_cm = args.target_height_cm
                auto_height = False

            w_in = cm_to_inches(args.target_width_cm)
            h_in = cm_to_inches(target_height_cm)

            eff_dpi_w = width_px / w_in
            eff_dpi_h = height_px / h_in

            print("\nAssuming print size:")
            if auto_height:
                print(f"  width  = {args.target_width_cm:.2f} cm")
                print(f"  height = {target_height_cm:.2f} cm (from aspect ratio)")
            else:
                print(f"  width  = {args.target_width_cm:.2f} cm")
                print(f"  height = {target_height_cm:.2f} cm (user-specified)")

            print("Effective DPI:")
            print(f"  horizontal: {eff_dpi_w:.2f} dpi")
            print(f"  vertical:   {eff_dpi_h:.2f} dpi")

            if eff_dpi_w >= target_dpi and eff_dpi_h >= target_dpi:
                print(f"\n✅ Image meets or exceeds {target_dpi:.0f} dpi at this size.")
            else:
                print(f"\n⚠️ Image does NOT reach {target_dpi:.0f} dpi at this size.")
        else:
            print("\n(No target width given; use --target-width-cm to test a book layout.)")

if __name__ == "__main__":
    main()
