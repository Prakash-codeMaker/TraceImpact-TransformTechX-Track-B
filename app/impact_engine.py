from __future__ import annotations

from collections import defaultdict, deque
from typing import Any

ALLOWED_CHANGE_TYPES = {
    "replace part",
    "remove part",
    "new supplier, same spec",
}
REQUIRED_TABLE_KEYS = {
    "products": "product_id",
    "assemblies": "assembly_id",
    "components": "component_id",
    "bom_lines": "bom_line_id",
    "tests": "test_id",
    "documents": "doc_id",
    "change_requests": "request_id",
}


class ImpactEngine:
    """Deterministic implementation of the supplied Track B impact rules."""

    def __init__(self, data: dict[str, list[dict[str, Any]]]):
        self.data = data
        self._validate_dataset()

        self.products = {row["product_id"]: row for row in data["products"]}
        self.components = {row["component_id"]: row for row in data["components"]}
        self.assemblies = {row["assembly_id"]: row for row in data["assemblies"]}
        self.parent_by_assembly = {
            row["assembly_id"]: row.get("parent_assembly_id") for row in data["assemblies"]
        }
        self.bom_by_component: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in data["bom_lines"]:
            self.bom_by_component[row["component_id"]].append(row)

        # Reverse indexes let each analysis inspect only records that may apply.
        self.tests_by_assembly: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.tests_by_class: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in data["tests"]:
            if row.get("applies_to_assembly_id"):
                self.tests_by_assembly[row["applies_to_assembly_id"]].append(row)
            if row.get("applies_to_component_class"):
                self.tests_by_class[row["applies_to_component_class"]].append(row)

        self.documents_by_assembly: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.documents_by_class: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in data["documents"]:
            if row.get("linked_assembly_id"):
                self.documents_by_assembly[row["linked_assembly_id"]].append(row)
            if row.get("linked_component_class"):
                self.documents_by_class[row["linked_component_class"]].append(row)

    @staticmethod
    def _require_text(row: dict[str, Any], field: str, label: str) -> str:
        value = row.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{label} has a missing or invalid {field}")
        return value

    @classmethod
    def _validate_change_request(cls, row: dict[str, Any], components: dict[str, dict[str, Any]]) -> None:
        """Validate one stored or user-pasted change request against the component catalogue."""
        if not isinstance(row, dict):
            raise ValueError("Change request must be an object")
        label = f"Change request {row.get('request_id', '<missing>')}"
        cls._require_text(row, "request_id", "Change request")
        change_type = cls._require_text(row, "change_type", label)
        component_id = cls._require_text(row, "component_id", label)
        if change_type not in ALLOWED_CHANGE_TYPES:
            raise ValueError(f"{label} has unsupported change type {change_type}")
        component = components.get(component_id)
        if component is None:
            raise ValueError(f"{label} references unknown component {component_id}")

        replacement_fields = ("replacement_component_id", "replacement_part_number")
        supplier_fields = ("current_supplier", "proposed_supplier", "specification_unchanged")
        if change_type == "replace part":
            if any(row.get(field) is not None for field in supplier_fields):
                raise ValueError(f"{label} must not include supplier-change fields")
            replacement_id = cls._require_text(row, "replacement_component_id", label)
            replacement = components.get(replacement_id)
            if replacement is None or replacement_id == component_id:
                raise ValueError(f"{label} has an invalid replacement component")
            supplied_part_number = row.get("replacement_part_number")
            if supplied_part_number is not None and supplied_part_number != replacement["part_number"]:
                raise ValueError(f"{label} replacement part number does not match its component")
        elif change_type == "remove part":
            if any(row.get(field) is not None for field in replacement_fields + supplier_fields):
                raise ValueError(f"{label} remove-part request contains fields for another change type")
        elif change_type == "new supplier, same spec":
            if any(row.get(field) is not None for field in replacement_fields):
                raise ValueError(f"{label} must not include replacement-part fields")
            if row.get("specification_unchanged") is not True:
                raise ValueError(f"{label} must explicitly state specification_unchanged=true")
            current = cls._require_text(row, "current_supplier", label)
            proposed = cls._require_text(row, "proposed_supplier", label)
            if current != component["supplier"]:
                raise ValueError(f"{label} current_supplier does not match the component record")
            if proposed == current:
                raise ValueError(f"{label} proposed supplier must differ from current supplier")

    def _validate_dataset(self) -> None:
        """Validate IDs, foreign keys, change semantics and hierarchy before serving."""
        if not isinstance(self.data, dict):
            raise ValueError("Dataset must be an object containing the required tables")

        missing_tables = sorted(set(REQUIRED_TABLE_KEYS) - set(self.data))
        if missing_tables:
            raise ValueError(f"Dataset is missing required tables: {', '.join(missing_tables)}")

        indexes: dict[str, set[str]] = {}
        for table, key in REQUIRED_TABLE_KEYS.items():
            rows = self.data[table]
            if not isinstance(rows, list):
                raise ValueError(f"{table} must be a list")
            ids: list[str] = []
            for row in rows:
                if not isinstance(row, dict):
                    raise ValueError(f"{table} contains a non-object row")
                value = self._require_text(row, key, table)
                ids.append(value)
            if len(ids) != len(set(ids)):
                raise ValueError(f"{table} contains duplicate {key} values")
            indexes[table] = set(ids)

        for row in self.data["products"]:
            self._require_text(row, "name", f"Product {row['product_id']}")

        for row in self.data["components"]:
            label = f"Component {row['component_id']}"
            for field in ("part_number", "class", "supplier", "lifecycle_status"):
                self._require_text(row, field, label)
        component_classes = {row["class"] for row in self.data["components"]}

        for row in self.data["assemblies"]:
            label = f"Assembly {row['assembly_id']}"
            for field in ("name", "revision", "product_id"):
                self._require_text(row, field, label)
            if row["product_id"] not in indexes["products"]:
                raise ValueError(f"{label} references unknown product {row['product_id']}")
            parent = row.get("parent_assembly_id")
            if parent is not None and (not isinstance(parent, str) or parent not in indexes["assemblies"]):
                raise ValueError(f"{label} references unknown parent {parent}")

        # Build local indexes here; instance indexes are created only after validation.
        assembly_rows = {row["assembly_id"]: row for row in self.data["assemblies"]}
        parent_by_assembly = {aid: row.get("parent_assembly_id") for aid, row in assembly_rows.items()}

        # Iterative three-colour traversal catches cycles without recursion-depth risk.
        state: dict[str, int] = {}
        for start in indexes["assemblies"]:
            current = start
            trail: list[str] = []
            while current is not None and state.get(current, 0) == 0:
                state[current] = 1
                trail.append(current)
                current = parent_by_assembly[current]
            if current is not None and state.get(current) == 1:
                raise ValueError(f"Assembly hierarchy contains a cycle at {current}")
            for aid in trail:
                state[aid] = 2

        # Parent and child must belong to the same product tree.
        for row in self.data["assemblies"]:
            parent = row.get("parent_assembly_id")
            if parent and assembly_rows[parent]["product_id"] != row["product_id"]:
                raise ValueError(
                    f"Assembly {row['assembly_id']} and parent {parent} belong to different products"
                )

        seen_refs: set[tuple[str, str]] = set()
        for row in self.data["bom_lines"]:
            label = f"BOM line {row['bom_line_id']}"
            assembly_id = self._require_text(row, "assembly_id", label)
            component_id = self._require_text(row, "component_id", label)
            designator = self._require_text(row, "ref_designator", label)
            if assembly_id not in indexes["assemblies"] or component_id not in indexes["components"]:
                raise ValueError(f"{label} references an unknown assembly or component")
            qty = row.get("qty")
            if type(qty) is not int or qty <= 0:
                raise ValueError(f"{label} must have a positive integer qty")
            ref_key = (assembly_id, designator)
            if ref_key in seen_refs:
                raise ValueError(f"{label} duplicates reference designator {designator} on {assembly_id}")
            seen_refs.add(ref_key)

        for row in self.data["tests"]:
            label = f"Test {row['test_id']}"
            self._require_text(row, "name", label)
            self._require_text(row, "type", label)
            aid = row.get("applies_to_assembly_id")
            cls = row.get("applies_to_component_class")
            if aid and aid not in indexes["assemblies"]:
                raise ValueError(f"{label} references unknown assembly {aid}")
            if cls and cls not in component_classes:
                raise ValueError(f"{label} references unknown component class {cls}")
            if not aid and not cls:
                raise ValueError(f"{label} has no applicability target")

        for row in self.data["documents"]:
            label = f"Document {row['doc_id']}"
            self._require_text(row, "title", label)
            self._require_text(row, "type", label)
            aid = row.get("linked_assembly_id")
            cls = row.get("linked_component_class")
            if aid and aid not in indexes["assemblies"]:
                raise ValueError(f"{label} references unknown assembly {aid}")
            if cls and cls not in component_classes:
                raise ValueError(f"{label} references unknown component class {cls}")
            if not aid and not cls:
                raise ValueError(f"{label} has no applicability target")

        component_by_id = {row["component_id"]: row for row in self.data["components"]}
        for row in self.data["change_requests"]:
            self._validate_change_request(row, component_by_id)

    def analyze(self, request: dict[str, Any]) -> dict[str, Any]:
        self._validate_change_request(request, self.components)
        request_id = request["request_id"]
        change_type = request["change_type"]
        component_id = request["component_id"]
        component = self.components[component_id]

        # Direct BOM placements establish the leaves; propagate every evidence path upward.
        direct_lines = self.bom_by_component.get(component_id, [])
        direct_assembly_ids = {line["assembly_id"] for line in direct_lines}
        impacted: dict[str, dict[str, Any]] = {}
        queue = deque()
        for line in direct_lines:
            aid = line["assembly_id"]
            record = impacted.setdefault(
                aid,
                {"assembly_id": aid, "impact_level": "direct", "evidence_ids": set(), "path_from_direct_use": []},
            )
            record["evidence_ids"].update({component_id, line["bom_line_id"]})
            queue.append((aid, line["bom_line_id"], (aid,)))

        while queue:
            current, origin_bom_id, path = queue.popleft()
            parent = self.parent_by_assembly.get(current)
            if not parent:
                continue
            record = impacted.setdefault(
                parent,
                {"assembly_id": parent, "impact_level": "parent", "evidence_ids": set(), "path_from_direct_use": []},
            )
            record["evidence_ids"].update({component_id, origin_bom_id, *path})
            candidate_path = path + (parent,)
            current_path = tuple(record["path_from_direct_use"])
            if not current_path or (len(candidate_path), candidate_path) < (len(current_path), current_path):
                record["path_from_direct_use"] = list(candidate_path)
            queue.append((parent, origin_bom_id, candidate_path))

        affected_ids = set(impacted)
        supplier_only = change_type == "new supplier, same spec"
        direct_bom_ids = sorted(line["bom_line_id"] for line in direct_lines)
        hierarchy_evidence = sorted(affected_ids)

        tests = []
        test_candidates: dict[str, dict[str, Any]] = {}
        for aid in affected_ids:
            for row in self.tests_by_assembly.get(aid, []):
                test_candidates[row["test_id"]] = row
        if affected_ids:
            for row in self.tests_by_class.get(component["class"], []):
                test_candidates[row["test_id"]] = row
        for test in test_candidates.values():
            target_assembly = test.get("applies_to_assembly_id")
            target_class = test.get("applies_to_component_class")
            assembly_match = bool(target_assembly and target_assembly in affected_ids)
            class_match = bool(target_class and target_class == component["class"] and affected_ids)
            if not (assembly_match or class_match):
                continue
            if supplier_only and test["type"].strip().lower() != "incoming inspection":
                continue

            reasons = []
            evidence = {test["test_id"]}
            if assembly_match:
                reasons.append({"rule": "test_applies_to_affected_assembly", "assembly_id": target_assembly})
                evidence.update(impacted[target_assembly]["evidence_ids"])
                evidence.add(target_assembly)
            if class_match:
                reasons.append({"rule": "test_applies_to_changed_component_class", "component_class": component["class"]})
                evidence.update({component_id, *direct_bom_ids, *hierarchy_evidence})
            tests.append(
                {
                    "test_id": test["test_id"],
                    "name": test["name"],
                    "type": test["type"],
                    "reasons": reasons,
                    "evidence_ids": sorted(evidence),
                }
            )

        documents = []
        document_candidates: dict[str, dict[str, Any]] = {}
        for aid in affected_ids:
            for row in self.documents_by_assembly.get(aid, []):
                document_candidates[row["doc_id"]] = row
        if affected_ids:
            for row in self.documents_by_class.get(component["class"], []):
                document_candidates[row["doc_id"]] = row
        for doc in document_candidates.values():
            target_assembly = doc.get("linked_assembly_id")
            target_class = doc.get("linked_component_class")
            assembly_match = bool(target_assembly and target_assembly in affected_ids)
            class_match = bool(target_class and target_class == component["class"] and affected_ids)
            if not (assembly_match or class_match):
                continue
            if supplier_only and doc["type"].strip().lower() != "supplier qualification":
                continue

            reasons = []
            evidence = {doc["doc_id"]}
            if assembly_match:
                reasons.append({"rule": "document_linked_to_affected_assembly", "assembly_id": target_assembly})
                evidence.update(impacted[target_assembly]["evidence_ids"])
                evidence.add(target_assembly)
            if class_match:
                reasons.append({"rule": "document_linked_to_changed_component_class", "component_class": component["class"]})
                evidence.update({component_id, *direct_bom_ids, *hierarchy_evidence})
            documents.append(
                {
                    "doc_id": doc["doc_id"],
                    "title": doc["title"],
                    "type": doc["type"],
                    "reasons": reasons,
                    "evidence_ids": sorted(evidence),
                }
            )

        assemblies = []
        for aid, record in sorted(impacted.items()):
            source = self.assemblies[aid]
            product = self.products[source["product_id"]]
            assemblies.append(
                {
                    **record,
                    "evidence_ids": sorted(record["evidence_ids"]),
                    "impact_level": "direct" if aid in direct_assembly_ids else "parent",
                    "name": source["name"],
                    "revision": source["revision"],
                    "product_id": source["product_id"],
                    "product_name": product["name"],
                }
            )

        policy = (
            "assemblies_plus_incoming_inspection_and_supplier_qualification_only"
            if supplier_only
            else "full_rules_1_to_4"
        )
        return {
            "request_id": request_id,
            "change_type": change_type,
            "component": component,
            "policy_applied": policy,
            "summary": {"assemblies": len(assemblies), "tests": len(tests), "documents": len(documents)},
            "assemblies": assemblies,
            "tests": sorted(tests, key=lambda row: row["test_id"]),
            "documents": sorted(documents, key=lambda row: row["doc_id"]),
            "traceability": {
                "direct_bom_line_ids": direct_bom_ids,
                "affected_assembly_ids": sorted(affected_ids),
            },
            "requires_engineer_approval": True,
            "review_warnings": ([
                "Replacement component existence is checked, but electrical, mechanical, footprint, rating and qualification equivalence are not established by the supplied rules or this prototype."
            ] if change_type == "replace part" else []),
            "disclaimer": "Synthetic demonstration only. Results require review by the responsible engineer before any production change.",
        }
