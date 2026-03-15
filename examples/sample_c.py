"""This module provides documented functions."""

class ReportGenerator:
    """
    ReportGenerator class that generates a report based on complex conditions.
    """

    def generate(self, data):
        """Creates a filtered list of records from *data* according to specific criteria.
Parameters
----------
data : iterable of dict
Iterable of mapping objects representing records.
Returns
-------
list of dict
A new list containing the records that satisfy the filtering rules."""
        report = []
        for record in data:
            if record['value'] > 10:
                if record['status'] == 'active':
                    report.append(record)
                elif record['priority'] > 5:
                    report.append(record)
        return report

def complex_calculation(x, y, z):
    """Compute a conditional product based on the signs of the inputs.
Parameters
----------
x : int or float
First input value.
y : int or float
Second input value.
z : int or float
Third input value.
Returns
-------
int or float
Result of the conditional multiplication according to the function's logic."""
    if x > 0:
        if y > 0:
            if z > 0:
                return x * y * z
            else:
                return x * y
        elif z > 0:
            return x * z
        else:
            return x
    elif y > 0:
        return y
    else:
        return 0

def nested_conditions(value):
    """Evaluate the numeric input and return a categorical string label.
Parameters
----------
value : int or float
The numeric value to evaluate.
Returns
-------
str
A string indicating the category:
- 'High Even' if value > 100 and even,
- 'High Odd' if value > 100 and odd,
- 'Medium' if 50 < value ≤ 100,
- 'Low' if value ≤ 50."""
    if value > 100:
        if value % 2 == 0:
            return 'High Even'
        else:
            return 'High Odd'
    elif value > 50:
        return 'Medium'
    else:
        return 'Low'