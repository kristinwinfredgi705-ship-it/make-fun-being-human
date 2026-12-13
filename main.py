"""Funniest One-Line Review of Being Human — make.fun entry.

The review treats being human as a product whose free trial ended at
eighteen and quietly turned into a subscription: rent is the monthly
fee, sleep is the nightly charge, aching knees that forecast rain are
the wear-and-tear nobody warned about, the warranty has expired, and
customer support turns out to be other confused users. Two stars: the
sunsets are nice, but the upkeep is relentless.

Running this file writes the review, exactly as judged, to
/output/entry.txt, creating the output directory first if needed.
It is deterministic and uses no network.
"""

import os

REVIEW = (
    "Free trial ended at 18: rent monthly, nightly charging, knees "
    "forecast rain, warranty expired, support is other confused users: "
    "★★☆☆☆"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
