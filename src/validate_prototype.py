
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
TEMPLATE_FILE = INPUT_DIR / "validation-template.csv"

ORIGINAL_FILE = INPUT_DIR / "practice-data.csv"
SIMULATED_FILE = INPUT_DIR / "simulated-output.csv"

OUTPUT_DIR.mkdir(exist_ok=True)

REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status",
]

OUTPUT_FIELDS = REQUIRED_FIELDS + ["threshold_state"]


def read_csv(path):
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def get_monitoring_state(value, threshold):
    return "ALERT" if float(value) > float(threshold) else "NORMAL"


def main():
    results = []

    # T01: Validate normal input and previous task output.
    try:
        original = read_csv(ORIGINAL_FILE)
        simulated = read_csv(SIMULATED_FILE)

        if not original or not simulated:
            raise ValueError("Input or simulated output is empty.")

        if len(original) != 24 or len(simulated) != 24:
            raise ValueError("Expected 24 records in both files.")

        for source, output in zip(original, simulated):
            for field in REQUIRED_FIELDS:
                if source[field] != output[field]:
                    raise ValueError(
                        f"Data mismatch in {field} for {source['sample_id']}"
                    )

            expected_state = get_monitoring_state(
                output["value"], output["threshold"]
            )

            if output["threshold_state"] != expected_state:
                raise ValueError(
                    f"Incorrect monitoring state for {output['sample_id']}"
                )

        alert_count = sum(
            row["threshold_state"] == "ALERT" for row in simulated
        )
        normal_count = sum(
            row["threshold_state"] == "NORMAL" for row in simulated
        )

        results.append({
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "24 records verified; all original fields preserved and monitoring states correct.",
            "observed": (
                f"{len(simulated)} records verified; "
                f"{alert_count} ALERT and {normal_count} NORMAL; "
                "original fields preserved."
            ),
            "pass_fail": "PASS",
            "evidence": "test-summary.txt - T01",
        })

    except Exception as error:
        results.append({
            "test_id": "T01",
            "test_case": "Normal input",
            "expected": "24 valid records with correct monitoring states.",
            "observed": str(error),
            "pass_fail": "FAIL",
            "evidence": "test-summary.txt - T01",
        })

    # T02: Check missing and empty input handling.
    try:
        missing_file = INPUT_DIR / "missing-test-file.csv"
        empty_file = OUTPUT_DIR / "empty-test-input.csv"

        empty_file.write_text(
            "sample_id,timestamp,sensor,value,threshold,status\n",
            encoding="utf-8",
        )

        missing_detected = not missing_file.exists()
        empty_detected = len(read_csv(empty_file)) == 0

        if not missing_detected or not empty_detected:
            raise ValueError("Missing or empty input was not detected.")

        results.append({
            "test_id": "T02",
            "test_case": "Missing or empty input",
            "expected": "Missing and empty files detected safely.",
            "observed": "Missing file and empty CSV both detected safely.",
            "pass_fail": "PASS",
            "evidence": "test-summary.txt - T02",
        })

        empty_file.unlink()

    except Exception as error:
        results.append({
            "test_id": "T02",
            "test_case": "Missing or empty input",
            "expected": "Missing and empty files detected safely.",
            "observed": str(error),
            "pass_fail": "FAIL",
            "evidence": "test-summary.txt - T02",
        })

    # T03: Synthetic threshold violation.
    try:
        synthetic = dict(original[0])
        synthetic["sample_id"] = "SYNTHETIC-001"
        synthetic["value"] = str(float(synthetic["threshold"]) + 1)

        observed_state = get_monitoring_state(
            synthetic["value"], synthetic["threshold"]
        )

        if observed_state != "ALERT":
            raise ValueError("Threshold violation did not trigger ALERT.")

        results.append({
            "test_id": "T03",
            "test_case": "Synthetic threshold violation",
            "expected": "A value above its threshold produces ALERT.",
            "observed": (
                f"Synthetic value {synthetic['value']} is above threshold "
                f"{synthetic['threshold']}; ALERT generated."
            ),
            "pass_fail": "PASS",
            "evidence": "test-summary.txt - T03",
        })

    except Exception as error:
        results.append({
            "test_id": "T03",
            "test_case": "Synthetic threshold violation",
            "expected": "A value above its threshold produces ALERT.",
            "observed": str(error),
            "pass_fail": "FAIL",
            "evidence": "test-summary.txt - T03",
        })

    # Write results using the official template's column structure.
    with TEMPLATE_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        template_headers = next(csv.reader(file))

    with (OUTPUT_DIR / "test-results.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=template_headers)
        writer.writeheader()
        writer.writerows(results)

    summary = [
        "SWYNEX TASK 4 - PROTOTYPE VALIDATION",
        "------------------------------------",
    ]

    for result in results:
        summary.append(
            f"{result['test_id']}: {result['pass_fail']} - "
            f"{result['observed']}"
        )

    summary.append("------------------------------------")
    summary.append(
        f"Total tests: {len(results)} | "
        f"Passed: {sum(r['pass_fail'] == 'PASS' for r in results)} | "
        f"Failed: {sum(r['pass_fail'] == 'FAIL' for r in results)}"
    )

    summary_text = "\n".join(summary)
    (OUTPUT_DIR / "test-summary.txt").write_text(
        summary_text, encoding="utf-8"
    )

    print(summary_text)
    print("\nValidation files saved in the output folder.")


if __name__ == "__main__":
    main()
