from ddgs import DDGS
import ast
import operator

from config import MAX_SEARCH_RESULTS


# --------------------------------
# TOOL 1: WEB SEARCH
# --------------------------------

def web_search(query):
    """
    Search the web and return useful results.
    """

    try:
        results = DDGS().text(
            query,
            max_results=MAX_SEARCH_RESULTS
        )

        search_results = []

        for result in results:
            search_results.append({
                "title": result.get("title", ""),
                "url": result.get("href", ""),
                "snippet": result.get("body", "")
            })

        return search_results

    except Exception as error:
        return {
            "error": f"Web search failed: {error}"
        }


# --------------------------------
# TOOL 2: CALCULATOR
# --------------------------------

def calculate(expression):
    """
    Safely evaluate basic mathematical expressions.
    """

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Only numbers are allowed.")

        elif isinstance(node, ast.BinOp):
            operation = allowed_operators.get(type(node.op))

            if operation is None:
                raise ValueError("This operator is not allowed.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent is too large.")

            return operation(left, right)

        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -evaluate(node.operand)

            if isinstance(node.op, ast.UAdd):
                return evaluate(node.operand)

            raise ValueError("This unary operator is not allowed.")

        else:
            raise ValueError("Invalid mathematical expression.")

    try:
        parsed_expression = ast.parse(expression, mode="eval")
        return evaluate(parsed_expression.body)

    except Exception as error:
        return f"Calculation failed: {error}"