
import json

from pathlib import Path


MEMORY_PATH = Path("vendor_memory.json")


def load_vendor_memory():

    if not MEMORY_PATH.exists():
        return []

    with open(
        MEMORY_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_vendor_memory(record):

    memory = load_vendor_memory()

    memory.append(record)

    with open(
        MEMORY_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            memory,
            file,
            indent=2
        )


def compare_with_previous_vendors(
    current_rating
):

    memory = load_vendor_memory()

    if not memory:

        return {
            "comparison_available": False,
            "summary":
                "No previous vendor reviews available."
        }

    previous_average = sum(
        v["risk_rating"] for v in memory
    ) / len(memory)

    if current_rating < previous_average:

        position = (
            "Higher risk than previous vendors"
        )

    elif current_rating > previous_average:

        position = (
            "Lower risk than previous vendors"
        )

    else:

        position = (
            "Similar risk to previous vendors"
        )

    return {

        "comparison_available": True,

        "previous_vendor_count":
            len(memory),

        "previous_average_rating":
            round(previous_average, 2),

        "current_rating":
            current_rating,

        "relative_position":
            position
    }
