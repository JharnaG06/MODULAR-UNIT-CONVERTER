# **📐 Modular Unit Converter and Ratio Manager**

## OVERVIEW:
This project is a Command-Line Interface (CLI) application developed in Pure Python for accurate and extensible unit conversion. It separates the core calculation logic from the configuration data, allowing users to easily add new units without modifying the source code. It demonstrates strong Object-Oriented Programming (OOP) principles and handles the errors as well in it.

## FEATURES:
It includes 3 functional modules, which meets projects minimum requirements, that are:

•	MODULE – 1: INPUT PARSER AND VALIDATOR:
It handles user input and ensures the unit belongs to the same family. (e.g: it prevents converting kilometers into litres).

•	MODULE – 2: CONVERSSION ENGINE:
It handles the core calculation of the program using OOP. It uses different classes to handle the different type of maths calculations.

•	MODULE – 3: UNIT CONFIGURATION MANAGER:
It manages all the unit data by reading conversion ratios in the file name config.json , which ensures the project is flexible.


## TECHNOLOGIES / TOOLS USED ARE:
•	Language: Python
•	Modules: built-in json , os

## INSTRUCTION FOR TESTING:

Command	Expected   |      Output / Result   |	Functionality Tested
10 mi to km	   |          Result: 16.0934 km    |	Linear Conversion (Distance).
32 f to c	    |      Result: 0.0 C	    |    Non-Linear Conversion(Temperature) using specialized logic.
5 liters to gal	     |     Result: 1.32086 gal	    |     Linear Conversion (Volume).
10 miles to liters   |	 Error: Cannot convert between different unit families: Distance to Volume   |	Input Validation
100 to liters	      |    Error: Wrong format. Please use: [(value) (unit1)] to (unit2)...  |	Input Parsing and Error Handling.








