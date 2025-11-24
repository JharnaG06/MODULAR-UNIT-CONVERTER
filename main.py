{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f20434cb-077a-4ded-a596-d288452de880",
   "metadata": {},
   "outputs": [],
   "source": [
    "# main.py\n",
    "# We import all the classes we need from our separate files\n",
    "from config_manager import UnitManager\n",
    "from parser_validator import InputParser\n",
    "from converter_engine import LinearConverter, TemperatureConverter\n",
    "\n",
    "def main():\n",
    "    print(\"--- Modular Unit Converter ---\")\n",
    "    print(\"Example: 5 mi to km | 98.6 F to C | Type 'quit' to exit.\")\n",
    "\n",
    "    # 1. Set up the core components\n",
    "    # Create an instance of the data manager and the input checker\n",
    "    manager = UnitManager()\n",
    "    parser = InputParser(manager)\n",
    "    \n",
    "    # 2. Tell the program which class to use for each unit family\n",
    "    converters = {\n",
    "        \"Distance\": LinearConverter(manager, \"Distance\"),\n",
    "        \"Volume\": LinearConverter(manager, \"Volume\"),\n",
    "        \"Temperature\": TemperatureConverter(manager)\n",
    "    }\n",
    "\n",
    "    while True:\n",
    "        try:\n",
    "            expression = input(\"\\nEnter conversion: \")\n",
    "            if expression.lower() in ('quit', 'exit'):\n",
    "                break\n",
    "\n",
    "            if not expression.strip():\n",
    "                continue\n",
    "\n",
    "            # Step A: Check and parse the user's input (using Module 2)\n",
    "            value, from_unit, to_unit, family = parser.parse(expression)\n",
    "            \n",
    "            # Step B: Pick the correct calculator (using Module 3)\n",
    "            converter = converters.get(family)\n",
    "            \n",
    "            # Step C: Get the final answer\n",
    "            result = converter.convert(value, from_unit, to_unit)\n",
    "            \n",
    "            # Step D: Print the result\n",
    "            print(f\"\\n✅ Result: {value} {from_unit.upper()} is equal to {result} {to_unit.upper()}\")\n",
    "\n",
    "        except (ValueError, ZeroDivisionError, NotImplementedError, TypeError) as e:\n",
    "            # If any error happens in any module, we catch it here and show a clear message\n",
    "            print(f\"\\n🛑 Error: {e}\")\n",
    "        except Exception as e:\n",
    "            print(f\"\\n🛑 An unexpected system error occurred: {e}\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
