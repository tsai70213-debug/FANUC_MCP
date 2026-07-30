from __future__ import annotations

import json
from typing import Any

from repository import get_parameter, load_parameters


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2)


def register_resources(mcp: Any) -> None:
    @mcp.resource("fanuc://manuals/b64700ct-01", mime_type="application/json")
    def get_manual_index() -> str:
        """取得本資料集的手冊資訊及參數索引。"""
        records = load_parameters()
        return _json(
            {
                "document": records[0]["document"] if records else None,
                "parameters": [
                    {
                        "parameter_no": record["parameter"]["parameter_no"],
                        "name": record["parameter"]["name"],
                        "status": record["parameter"]["status"],
                    }
                    for record in records
                ],
            }
        )

    @mcp.resource("fanuc://parameters/{parameter_no}", mime_type="application/json")
    def get_parameter_resource(parameter_no: str) -> str:
        """以 fanuc://parameters/{parameter_no} 讀取單一參數。"""
        try:
            number = int(parameter_no)
        except ValueError:
            return _json({"found": False, "error": "parameter_no must be an integer"})
        record = get_parameter(number)
        return _json({"found": record is not None, "record": record})
