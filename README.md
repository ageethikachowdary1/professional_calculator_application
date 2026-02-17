# Professional Command-Line Calculator (Module 4)

## Project Overview
This project implements a modular, object-oriented command-line calculator in Python as part of the Module 4 assignment.  
The application demonstrates clean architecture, structured error handling, comprehensive testing, and automated continuous integration.

The system supports arithmetic computation through a REPL interface while maintaining calculation history and enforcing full test coverage.

---

## Features

### REPL Interface
The calculator operates in a continuous Read–Eval–Print Loop, allowing repeated interaction without restarting the program.

Supported arithmetic operations:
- Addition (+)
- Subtraction (−)
- Multiplication (*)
- Division (/)

Available commands:
- `help` – displays usage information  
- `history` – shows calculations performed during the session  
- `exit` – terminates the program  

---

## Software Design

### Modular Architecture
The project follows a structured layout:

```
app/
  calculator/     REPL logic, history management, program entry
  calculation/    Calculation data model and factory
  operation/      Individual arithmetic operation classes
tests/            Unit and parameterized test cases
.github/workflows Continuous integration configuration
```

### Object-Oriented Principles
- Encapsulation of operations into dedicated classes  
- Use of a factory pattern (`CalculationFactory`) to create calculation objects  
- Separation of concerns across modules  
- Reusable and maintainable code structure following the DRY principle  

---

## Error Handling Strategy

Two complementary approaches are implemented:

**LBYL (Look Before You Leap)**  
Prevents invalid operations such as division by zero before execution.

**EAFP (Easier to Ask Forgiveness than Permission)**  
Uses exception handling to manage invalid numeric input and unexpected runtime conditions.

---

## Testing and Coverage

The project includes:

- Unit tests for operations, calculations, and history handling  
- Parameterized tests covering multiple input scenarios  
- Automated coverage measurement using `pytest-cov`  

All executable code paths are tested, achieving:

**100% test coverage**

Running tests:
```
pytest
```

---

## Continuous Integration

GitHub Actions is configured to:

1. Install project dependencies  
2. Execute all test cases  
3. Enforce a minimum of **100% coverage**  

Any coverage drop below this threshold causes the CI workflow to fail.

---

## Running the Application

```
python3 -m app.calculator
```

---

## Submission Contents

The GitHub repository contains:

- Complete source code  
- Automated test suite  
- Continuous integration workflow  
- Project documentation  

---

## Learning Outcomes

This assignment demonstrates:

- Application of object-oriented programming in Python  
- Design of modular and maintainable software systems  
- Implementation of structured error handling  
- Development of comprehensive automated tests  
- Use of continuous integration for quality assurance  


---

## Technologies Used
Python, pytest, pytest-cov, Git, GitHub, GitHub Actions

---

## License
This project is developed for academic purposes as part of coursework.
