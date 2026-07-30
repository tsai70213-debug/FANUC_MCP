from __future__ import annotations

from typing import Any

from repository import get_parameter, load_parameters, search_parameters


def register_tools(mcp: Any) -> None:
    @mcp.tool()
    def get_fanuc_parameter(parameter_no: int) -> dict[str, Any]:
        """取得指定 FANUC 參數。找不到時回傳 found=false；未解析資料仍原樣回傳。"""
        record = get_parameter(parameter_no)
        return {"found": record is not None, "record": record}

    @mcp.tool()
    def list_fanuc_parameters(include_unresolved: bool = True) -> list[dict[str, Any]]:
        """列出資料集中所有 FANUC 參數，可選擇排除 unresolved 紀錄。"""
        return [
            record
            for record in load_parameters()
            if include_unresolved or record["parameter"]["status"] != "unresolved"
        ]

    @mcp.tool()
    def search_fanuc_parameters(
        query: str, include_unresolved: bool = True
    ) -> list[dict[str, Any]]:
        """依參數編號、名稱、摘要或關鍵字搜尋 FANUC 參數。"""
        return search_parameters(query, include_unresolved)

    @mcp.tool()
    def compare_fanuc_parameters(parameter_numbers: list[int]) -> dict[str, Any]:
        """一次取得多個 FANUC 參數，並分開列出不存在的編號。"""
        records = [record for number in parameter_numbers if (record := get_parameter(number))]
        found_numbers = {record["parameter"]["parameter_no"] for record in records}
        return {
            "records": records,
            "not_found": [number for number in parameter_numbers if number not in found_numbers],
        }
