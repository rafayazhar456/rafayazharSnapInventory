"""Student module (TODOs 3-5): filters detections by confidence, counts categories, and builds a CSV."""
import csv
import io


def filter_predictions(predictions, threshold):
    filtered = []

    for prediction in predictions:
        if prediction["confidence"] >= threshold:
            filtered.append(prediction)

    return filtered # Task 3 Completed


def count_labels(predictions):
    counts = {}

    for prediction in predictions:
        label = prediction["label"]

        if label in counts:
            counts[label] += 1
        else:
            counts[label] = 1

    return counts # Task 4 Completed


def inventory_csv(counts):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["category", "count"])

    # TODO 5: Write one [category, count] row for each entry in counts using
    # writer.writerow. Keep the supplied header above and return statement below.
    raise NotImplementedError("TODO 5 · Export the inventory in inventory.py")

    return output.getvalue()
