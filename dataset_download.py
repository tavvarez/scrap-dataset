from bing_image_downloader import downloader

SEARCH_TERMS = {
    "bottle_ok": [
        "water bottle production line",
        "plastic water bottles factory conveyor",
        "bottling plant conveyor belt"
    ],
    "bottle_damaged": [
        "crushed plastic bottle",
        "damaged water bottle packaging",
        "deformed plastic bottle"
    ],
    "bottle_no_cap": [
        "plastic bottle without cap",
        "water bottle missing cap"
    ],
    "label_misaligned": [
        "water bottle label peeling",
        "misaligned bottle label",
        "crooked bottle label"
    ]
}

for label, queries in SEARCH_TERMS.items():
    for query in queries:
        downloader.download(
            query,
            limit=80,
            output_dir="dataset_raw",
            adult_filter_off=True,
            force_replace=False,
            timeout=60
        )