# Waste Classifier

This project is a student-friendly end-to-end pipeline for waste classification:

1. Upload an image in Streamlit.
2. Detect objects with YOLO.
3. Map labels to waste attributes.
4. Generate a small DSL.
5. Parse the DSL with a PPL-style grammar.
6. Interpret rules and classify the waste item.

## Project structure

```text
waste-classifier/
|-- app.py
|-- requirements.txt
|-- README.md
|-- grammar/
|   `-- Waste.g4
|-- parser/
|   |-- dsl_parser.py
|   `-- generated/
|-- image/
|   |-- yolo_detector.py
|   `-- label_mapper.py
|-- converter/
|   `-- dsl_generator.py
|-- interpreter/
|   `-- visitor_impl.py
|-- engine/
|   `-- classifier.py
|-- model/
|   |-- item.py
|   `-- rule.py
|-- assets/
|   `-- sample_images/
`-- tests/
    |-- test_cases.dsl
    `-- test_pipeline.py
```

## Quick start

```powershell
python -m pip install -r requirements.txt
streamlit run app.py
```

## Demo flow

- Upload one of the sample images under `assets/sample_images`.
- The detector tries Ultralytics YOLO first.
- If YOLO is unavailable, the app falls back to filename-based demo detection so the rest of the PPL pipeline still works.

This makes the project easy to demo even on a machine that does not yet have YOLO weights downloaded.

## DSL examples

```text
rule recyclable: material == "plastic" OR material == "metal" OR material == "glass" OR material == "paper"
rule organic: material == "organic"
rule hazardous: material == "hazardous"

item "bottle" material "plastic" confidence 0.92
item "banana" material "organic" confidence 0.88
```

## ANTLR note

The repository already includes:

- `grammar/Waste.g4` for the DSL grammar
- generated ANTLR parser files in `parser/generated/grammar`
- an ANTLR-backed interpreter runtime used by the app

The app now parses DSL through the generated ANTLR parser. If you need to regenerate those files, keep the toolchain on ANTLR 4.9.2 to match the committed runtime dependency:

```powershell
java -jar C:\antlr\antlr-4.9.2-complete.jar -Dlanguage=Python3 -visitor -o parser/generated grammar/Waste.g4
```

The handwritten parser in `parser/dsl_parser.py` is kept only as a reference/prototype module.

## Run tests

```powershell
python -m unittest discover -s tests -v
```
