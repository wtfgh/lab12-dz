#utilities

def validate_numbers(a, b):
    try:
        float(a)
        float(b)
        return True
    except ValueError:
        return False

def format_result(operation, a, b, result):
    return f"{a} {operation} {b} = {result}"

def get_operation_symbol(operation_name, operations_dict):
    return operations_dict.get(operation_name, '?')