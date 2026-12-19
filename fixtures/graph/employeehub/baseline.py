# Synthetic source for static parsing only. The framework is not loaded.
class Employee:
    @app.get('/employees/summary')
    def summary(value):
        return Employee.legacy(Employee.name(value))

    def name(value):
        return f'{value}'

    def legacy(value):
        return value


class Payroll:
    def pdf(record):
        return record
