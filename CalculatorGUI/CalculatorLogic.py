
class CalculatorLogic:
    # This is for the getter and setter of the calculator variable
    def __init__(self):
        # variables and parameters
        self._num1 = 1
        self._num2 = 1
        self._result = 0
        self._isdigit = True
        self._is_operand = False
        self._is_operators =''
        self.num1 = 0
        self.num2 = 0
        self.operator = ""

    def get_num1(self):
        return self._num1
    def get_num2(self):
        return self._num2
    def get_result(self):
        return self._result
    def get_isdigit(self):
        return self._isdigit
    def get_is_operand(self):
        return self._is_operand
    def get_is_operators(self):
        return self._is_operators

    def set_num1(self, num1):
        self._num1 = num1
    def set_num2(self, num2):
        self._num2 = num2
    def set_result(self, result):
        self._result = result
    def set_isdigit(self, isdigit):
        self._isdigit = isdigit
    def set_is_operand(self, is_operand):
        self._is_operand = is_operand
    def set_is_operators(self, is_operators):
        self._is_operators = is_operators

    #this is for the calculator method using the dictionary
    def operand_selection(self, n1, n2, op):
        # A clean way to handle operations using a dictionary
        operations = {
            "+": lambda: n1 + n2,
            "-": lambda: n1 - n2,
            "*": lambda: n1 * n2,
            "/": lambda: n1 / n2 if n2 != 0 else "Error"
        }

        # Look up the operator in the dictionary and run the lambda
        if op in operations:
            return operations[op]()
        return 0