# CubeDots Archviz Studio

Plan an architectural CGI campaign, review the images against approved drawings, and check the export folder before delivery.

This repository pairs a [visual review playbook](SKILL.md) with a read-only Python checker. Artists can use the playbook with any renderer. The checker runs independently of Blender and Autodesk software.

## Quick start

Use Python 3.11 or later. From the repository root, install Pillow and check a folder of ten images with a 7,680-pixel long edge.

```sh
python -m pip install -r requirements.txt
python scripts/check_delivery.py ./exports --count 10 --long-edge 7680
```

Replace `./exports` with your image folder. Use `--long-edge 3840` for a 4K UHD long edge. Run clean and branded sets separately.

## What the checker catches

| Check | Example |
| --- | --- |
| File count | Nine images delivered when ten were expected |
| Long edge | A 3840 × 2160 draft in a 7680-pixel set |
| Exact duplicates | The same file copied under two names |
| Decoding | A damaged image Pillow cannot open |

The checker reads JPEG, PNG, TIFF and WebP files directly inside the chosen folder. It skips subfolders and other formats. Exit code 0 means the checks passed. Exit code 1 indicates a failed check or processing error. Review the terminal output for details.

A portrait at 5120 × 7680 and a landscape at 7680 × 4320 both pass the same long-edge check. Verify aspect ratios, shot IDs and native versus upscaled resolution separately. Re-encoded duplicates can escape the byte comparison.

## Review a campaign

1. Match the latest approved plan, elevation and camera revisions. Record discrepancies by sheet, object and measured difference.
2. Test a full-building view and a close detail before applying lighting or material changes across the set.
3. Compare silhouettes, balcony edges, glazing and railings against the original after any AI-assisted edit.
4. Inspect each final image at full size. Run the checker and record any unresolved issues before handoff.

## Run the tests

```sh
python -m unittest discover -s tests
```

The tests create temporary images and exercise valid exports, missing files, duplicates, incorrect dimensions and unreadable files.

## Protect project data

Keep client drawings, models, renders, credentials and private review notes outside the repository. Use synthetic examples for bug reports.
