import json
import sys

import yaml

from evaluate import evaluate_model


def load_params():
    with open("../params.yaml", "r") as f:
        return yaml.safe_load(f)


def load_metrics():
    with open("../metrics/metrics.json", "r") as f:
        return json.load(f)


params = load_params()
accuracy_min = params.get("accuracy_min", 0.0)

try:
    metrics = load_metrics()
except (json.JSONDecodeError, IOError):
    print("Файл с метриками не найден")
    try:
        evaluate_model()
        metrics = load_metrics()
    except FileNotFoundError:
        print("Модель не найдена, метрика accuracy принята за 0.0")
        metrics = {"accuracy": 0.0}

accuracy = metrics.get("accuracy", 0.0)

if accuracy < accuracy_min:
    sys.exit(1)  # в случае нарушения код ошибки отличен от 0
else:
    sys.exit(0)
