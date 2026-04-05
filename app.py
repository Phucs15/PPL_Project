from __future__ import annotations

from typing import Any

try:
    import streamlit as st
except ImportError:  # pragma: no cover - exercised only when Streamlit is missing.
    st = None

from converter.dsl_generator import DEFAULT_RULES, build_program
from image.label_mapper import map_detections
from image.yolo_detector import YOLODetector
from interpreter.visitor_impl import WasteDSLInterpreter

MANUAL_LABEL_OPTIONS = ["auto-detect", "bottle", "banana", "battery", "can", "paper"]


def _render_table(title: str, rows: list[dict[str, Any]]) -> None:
    st.subheader(title)
    if rows:
        st.dataframe(rows, use_container_width=True)
    else:
        st.info("No data available for this step.")


def _build_manual_detection(selected_label: str) -> list[dict[str, Any]]:
    if selected_label == "auto-detect":
        return []
    return [
        {
            "label": selected_label,
            "confidence": 0.99,
            "bbox": None,
            "source": "manual-demo",
        }
    ]


def run_streamlit_app() -> None:
    st.set_page_config(page_title="Waste Classifier Pipeline", layout="wide")
    st.title("YOLO + DSL + ANTLR Waste Classifier")
    st.caption(
        "Upload an image, detect waste objects, generate DSL, parse it, and classify the result."
    )

    detector = YOLODetector()

    with st.sidebar:
        st.header("Rules")
        rules_text = st.text_area("Rule DSL", value=DEFAULT_RULES, height=220)
        manual_label = st.selectbox(
            "Demo fallback label",
            MANUAL_LABEL_OPTIONS,
            help="Used only when YOLO is unavailable or detects nothing.",
        )
        st.info(
            "Tip: sample files in assets/sample_images are named to trigger the fallback detector."
        )

    uploaded_file = st.file_uploader(
        "Upload a waste image",
        type=["jpg", "jpeg", "png", "bmp", "webp", "ppm"],
    )

    if uploaded_file is None:
        st.write("Sample DSL")
        st.code(build_program([]), language="text")
        return

    image_bytes = uploaded_file.getvalue()
    st.image(image_bytes, caption=uploaded_file.name, use_container_width=True)

    detections = detector.detect(image_bytes=image_bytes, filename=uploaded_file.name)
    if not detections:
        detections = _build_manual_detection(manual_label)

    mapped_items = map_detections(detections)
    dsl_program = build_program(mapped_items, rules_block=rules_text)
    interpreter = WasteDSLInterpreter()

    try:
        result = interpreter.interpret(dsl_program)
    except ValueError as exc:
        st.error(str(exc))
        return

    st.write(f"Detector backend: `{detector.backend_name}`")
    if detector.last_error:
        st.caption(detector.last_error)

    _render_table("Detected Objects", detections)
    _render_table(
        "Mapped Waste Attributes",
        [item.as_dict() for item in result.items],
    )

    st.subheader("Generated DSL")
    st.code(dsl_program, language="text")

    st.subheader("Parse Tree")
    st.code(result.parse_tree, language="text")

    _render_table(
        "Classification Result",
        [entry.as_dict() for entry in result.classifications],
    )


def main() -> None:
    if st is None:
        raise SystemExit(
            "Streamlit is not installed. Run `python -m pip install -r requirements.txt` "
            "and then `streamlit run app.py`."
        )
    run_streamlit_app()


if __name__ == "__main__":
    main()
