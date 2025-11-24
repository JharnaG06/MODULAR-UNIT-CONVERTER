# **📝 Project Statement: Modular Unit Converter**

##1. Problem Statement-
Standard unit conversion tools and libraries are often in a fixed set of units and ratios. This design introduces two main issues:

- Poor Flexibility: Adding a new unit (e.g., a specific unit or a currency) requires modifying and recompiling the source code, which can cause error.
-Maintenance: If a global standard conversion (e.g., a new constant is clarified), a full code update is necessary.

##This project addresses this by creating a modular, data-driven system where all unit definitions and conversion ratios are managed externally via a configuration file (config.json).

##2. Scope of the Project-
The project is a Command-Line Interface (CLI) tool written in Python that provides accurate, two-way conversion between units belonging to the same family.
The current scope of the implemented system covers:
-	Unit Families: Distance, Volume, and Temperature.
-	Conversion Logic: Implementation of two distinct conversion strategies: Linear (for Distance/Volume, using multiplication/division) and Non-Linear (for Temperature, using specific formulas).
-	Data Source: Unit definitions are strictly loaded from the config.json file on startup.

##3. Target Users-
The primary users for this tool are:
-	Students/Academics: Requiring quick, reliable conversions for science or engineering problems.
-	Engineers/Developers: Needing a configurable system where new units can be easily added without changing the core application logic.
-	Hobbyists: Seeking a simple, non-internet dependent conversion utility.

##4. High-Level Features-
The system achieves its goals through the following high-level features:
-	Data-Driven Configuration: All unit definitions and ratios are loaded from the external config.json file, demonstrating separation of concerns (data and logic).
-	Strong Input Validation: The system validates user input to ensure a numerical value is provided and the two units requested for conversion belong to the same unit family.
-	Object-Oriented Calculation Engine: Utilizes separate, different classes (Linear-Converter, Temperature-Converter) to handle different types of mathematical operations, which maintains the code properly.
-	Flexible Unit Identification: The system recognizes both the full unit name (e.g., kilometer) and its abbreviation (e.g., km) in a case-insensitive manner.

