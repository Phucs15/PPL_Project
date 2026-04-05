from __future__ import annotations

import unittest
from pathlib import Path

from converter.dsl_generator import build_program
from image.label_mapper import map_detections
from image.yolo_detector import YOLODetector
from interpreter.visitor_impl import WasteDSLInterpreter
from parser.antlr_parser import parse_dsl_with_antlr


class WastePipelineTests(unittest.TestCase):
    def test_end_to_end_classification(self) -> None:
        detections = [
            {"label": "bottle", "confidence": 0.92},
            {"label": "banana", "confidence": 0.88},
            {"label": "battery", "confidence": 0.95},
        ]
        mapped_items = map_detections(detections)
        program = build_program(mapped_items)
        result = WasteDSLInterpreter().interpret(program)

        classifications = {
            entry.item_name: entry.classification for entry in result.classifications
        }
        self.assertEqual(classifications["bottle"], "recyclable")
        self.assertEqual(classifications["banana"], "organic")
        self.assertEqual(classifications["battery"], "hazardous")
        self.assertTrue(result.parse_tree.startswith("(program"))

    def test_confidence_rule_parses_and_matches(self) -> None:
        dsl = "\n".join(
            [
                'rule premium: material == "plastic" AND confidence >= 0.90',
                'item "bottle" material "plastic" confidence 0.92',
            ]
        )

        result = WasteDSLInterpreter().interpret(dsl)
        self.assertEqual(result.classifications[0].classification, "premium")
        self.assertTrue(result.parse_tree.startswith("(program"))

    def test_generated_antlr_parser_builds_ast(self) -> None:
        program, parse_tree = parse_dsl_with_antlr(
            'rule organic: material == "organic"\nitem "banana" material "organic"'
        )

        self.assertEqual(program.statements[0].name, "organic")
        self.assertEqual(program.statements[1].name, "banana")
        self.assertTrue(parse_tree.startswith("(program"))

    def test_filename_fallback_detector(self) -> None:
        detector = YOLODetector()
        sample_path = Path("assets/sample_images/battery.ppm")
        detections = detector.detect(image_path=sample_path)

        self.assertTrue(detections)
        self.assertEqual(detections[0]["label"], "battery")


if __name__ == "__main__":
    unittest.main()
