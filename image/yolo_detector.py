from __future__ import annotations

import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any


class YOLODetector:
    def __init__(self, model_name: str = "yolov8n.pt"):
        self.model_name = model_name
        self._model: Any = None
        self.backend_name = "filename-fallback"
        self.last_error = ""

    def detect(
        self,
        image_bytes: bytes | None = None,
        filename: str | None = None,
        image_path: str | Path | None = None,
    ) -> list[dict[str, Any]]:
        detections = self._detect_with_ultralytics(
            image_bytes=image_bytes,
            filename=filename,
            image_path=image_path,
        )
        if detections:
            self.backend_name = "ultralytics-yolo"
            return detections

        fallback_name = filename
        if fallback_name is None and image_path is not None:
            fallback_name = Path(image_path).name

        self.backend_name = "filename-fallback"
        return self._detect_from_filename(fallback_name)

    def _detect_with_ultralytics(
        self,
        image_bytes: bytes | None,
        filename: str | None,
        image_path: str | Path | None,
    ) -> list[dict[str, Any]]:
        try:
            from ultralytics import YOLO
        except Exception:
            self.last_error = (
                "Ultralytics is not installed, so the app is using the fallback demo detector."
            )
            return []

        temp_path: str | None = None
        source: str | Path | None = image_path
        try:
            if source is None and image_bytes is not None:
                suffix = Path(filename or "upload.jpg").suffix or ".jpg"
                temp_path = self._write_temp_image(image_bytes, suffix)
                source = temp_path

            if source is None:
                self.last_error = "No image source was provided to the detector."
                return []

            model = self._get_model(YOLO)
            results = model.predict(source=source, verbose=False)
            return self._serialize_results(results)
        except Exception as exc:
            self.last_error = f"YOLO detection failed, using fallback instead: {exc}"
            return []
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

    def _get_model(self, yolo_cls: Any) -> Any:
        if self._model is None:
            self._model = yolo_cls(self.model_name)
        return self._model

    def _write_temp_image(self, image_bytes: bytes, suffix: str) -> str:
        with NamedTemporaryFile(delete=False, suffix=suffix) as handle:
            handle.write(image_bytes)
            return handle.name

    def _serialize_results(self, results: Any) -> list[dict[str, Any]]:
        serialized: list[dict[str, Any]] = []
        for result in results or []:
            names = getattr(result, "names", {})
            boxes = getattr(result, "boxes", None)
            if boxes is None:
                continue

            for box in boxes:
                label_id = int(self._extract_scalar(getattr(box, "cls", None)) or 0)
                confidence = float(self._extract_scalar(getattr(box, "conf", None)) or 0.0)
                bbox = self._extract_bbox(getattr(box, "xyxy", None))
                label = names.get(label_id, str(label_id))
                serialized.append(
                    {
                        "label": str(label).lower(),
                        "confidence": round(confidence, 4),
                        "bbox": bbox,
                        "source": "yolo",
                    }
                )

        if not serialized:
            self.last_error = "YOLO ran but no objects matched the current image."
        return serialized

    def _extract_scalar(self, value: Any) -> Any:
        if value is None:
            return None
        if hasattr(value, "item"):
            return value.item()
        if hasattr(value, "__len__") and not isinstance(value, (str, bytes)):
            if len(value) == 0:
                return None
            first = value[0]
            if hasattr(first, "item"):
                return first.item()
            return first
        return value

    def _extract_bbox(self, value: Any) -> list[float] | None:
        if value is None:
            return None
        if hasattr(value, "tolist"):
            data = value.tolist()
        else:
            data = value

        if isinstance(data, list) and data and isinstance(data[0], list):
            data = data[0]
        if not isinstance(data, list):
            return None
        return [round(float(point), 2) for point in data]

    def _detect_from_filename(self, filename: str | None) -> list[dict[str, Any]]:
        if not filename:
            self.last_error = (
                "Fallback detector could not infer an object. Choose a demo fallback label in the UI."
            )
            return []

        normalized = Path(filename).stem.lower().replace("_", " ").replace("-", " ")
        keyword_map = {
            "bottle": "bottle",
            "banana": "banana",
            "battery": "battery",
            "can": "can",
            "paper": "paper",
            "cup": "cup",
        }

        for keyword, label in keyword_map.items():
            if keyword in normalized:
                self.last_error = "Using filename-based demo detection."
                return [
                    {
                        "label": label,
                        "confidence": 0.99,
                        "bbox": None,
                        "source": "filename-fallback",
                    }
                ]

        self.last_error = (
            "Fallback detector found no known keyword in the file name. "
            "Try the sample images or pick a demo fallback label."
        )
        return []
