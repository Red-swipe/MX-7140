"""Bridge between the pywebview frontend and the calculator core.

Every method mirrors one of the old ``/api/*`` routes and returns the same
response dict the controller produced there. No HTTP server is involved.
"""

from .calculator_core import CalculatorController, format_exact_fraction

# One controller for the process, created at startup.
CONTROLLER = CalculatorController()


class Api:
    """Exposed to JS as ``window.pywebview.api``."""

    def __init__(self, controller=None):
        self.controller = controller if controller is not None else CONTROLLER

    def press(self, payload):
        return self.controller.press_key(payload or {})

    def evaluate(self, payload):
        payload = dict(payload or {})
        payload["key"] = "equals"
        return self.controller.press_key(payload)

    def fraction(self, payload):
        payload = payload or {}
        if "value" not in payload:
            return {"ok": False, "error": "missing value"}
        value = float(payload["value"])
        mixed = bool(payload.get("mixed", False))
        return {
            "result": format_exact_fraction(value, mixed),
            "success": True,
            "ok": True,
        }

    def settings(self, payload=None):
        if not payload:
            return {"ok": True, "settings": self.controller.get_settings()}
        return self.controller.set_settings(payload)

    def setup_update(self, payload):
        payload = payload or {}
        return self.controller.update_setup_setting(
            payload.get("key"), payload.get("value"))

    def matrix_set(self, payload):
        payload = payload or {}
        return self.controller.set_matrix(
            payload.get("matrix", ""),
            payload.get("rows", 0),
            payload.get("cols", 0),
            payload.get("data", []),
        )

    def vector_set(self, payload):
        payload = payload or {}
        return self.controller.set_vector(
            payload.get("vector", ""),
            payload.get("dim", 0),
            payload.get("data", []),
        )

    def statistics_set(self, payload):
        payload = payload or {}
        return self.controller.set_statistics(
            payload.get("type", 0), payload.get("data", []))

    def statistics_calculate(self, payload):
        payload = payload or {}
        return self.controller.calculate_statistics(
            payload.get("type", 0), payload.get("data", []))

    def distribution_calculate(self, payload):
        payload = payload or {}
        return self.controller.calculate_distribution(
            payload.get("type", 0), payload.get("params", {}))

    def table_calculate(self, payload):
        payload = payload or {}
        return self.controller.calculate_table(
            payload.get("expression", ""),
            payload.get("start"),
            payload.get("end"),
            payload.get("step"),
        )

    def equation_solve(self, payload):
        payload = payload or {}
        return self.controller.solve_equation(
            payload.get("kind", "polynomial"),
            payload.get("coefficients", []),
            payload.get("count", payload.get("degree", 2)),
        )

    def inequality_solve(self, payload):
        payload = payload or {}
        return self.controller.solve_inequality(
            payload.get("degree", 2),
            payload.get("operator", ">"),
            payload.get("coefficients", []),
        )

    def spreadsheet(self, payload=None):
        return self.controller.get_spreadsheet()

    def spreadsheet_set(self, payload):
        payload = payload or {}
        ref = payload.get("cell", payload.get("cell_ref", ""))
        val = payload.get(
            "value", payload.get("formula", payload.get("val", "")))
        return self.controller.set_spreadsheet_cell(ref, val)

    def spreadsheet_clear(self, payload=None):
        return self.controller.clear_spreadsheet()

    def matrix_calculate(self, payload):
        payload = payload or {}
        return self.controller.calculate_matrix(
            payload.get("op", payload.get("operation", "")),
            payload.get("a", payload.get("matrix", payload.get("A"))),
            payload.get("b", payload.get("B")),
            payload.get("scalar", payload.get("k")),
            payload.get("n", payload.get("size")),
        )

    def vector_calculate(self, payload):
        payload = payload or {}
        return self.controller.calculate_vector(
            payload.get("op", payload.get("operation", "")),
            payload.get("a", payload.get("vector", payload.get("A"))),
            payload.get("b", payload.get("B")),
            payload.get("scalar", payload.get("k")),
        )

    def ratio_calculate(self, payload):
        payload = payload or {}
        return self.controller.calculate_ratio(
            payload.get("type", payload.get("ratio_type", 1)),
            payload.get("a", 0),
            payload.get("b", 0),
            payload.get("c", payload.get("d", payload.get("c_or_d", 0))),
        )

    def convert(self, payload):
        payload = payload or {}
        return self.controller.convert_units_calc(
            payload.get("category", "Length"),
            payload.get("from", payload.get("from_unit", "")),
            payload.get("to", payload.get("to_unit", "")),
            payload.get("value", payload.get("val", 0.0)),
        )

    def reset(self, payload):
        payload = payload or {}
        return self.controller.reset_calculator(
            payload.get("target", payload.get("reset", "all")))

    def calc(self, payload):
        payload = payload or {}
        return self.controller.calc_evaluate(
            payload.get("expression", ""),
            payload.get("values", payload.get("variables")),
        )

    def solve(self, payload):
        payload = payload or {}
        return self.controller.solve_equation_newton(
            payload.get("expression", ""),
            payload.get("variable", "X"),
            payload.get("guess", payload.get("x0", 0.0)),
        )

    def variables(self, payload=None):
        if payload and ("name" in payload or "variable" in payload):
            return self.controller.set_variable(
                payload.get("name", payload.get("variable")),
                payload.get("value", 0),
            )
        return self.controller.get_variables()
