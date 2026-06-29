from __future__ import annotations


class OcrTool:
    def extract_document_fields(self, text_blob: str) -> dict[str, str]:
        return {"raw_text": text_blob, "provider": "mock_ocr"}
