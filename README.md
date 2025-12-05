# dpi_calculator

---

Example usages

Just inspect the image and max size at 300 dpi:

python image_dpi_info.py my_image.png


Check if it’s at least 300 dpi for A5-ish size (14.8 × 21 cm):

python image_dpi_info.py my_image.png \
    --target-width-cm 21 --target-height-cm 14.8
