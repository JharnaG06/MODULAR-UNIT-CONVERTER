{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ad785d45-62cd-42b6-8955-e7cd7278985e",
   "metadata": {},
   "outputs": [],
   "source": [
    "# parser_validator.py\n",
    "import re\n",
    "\n",
    "class InputParser:\n",
    "    \"\"\"\n",
    "    This class reads the user's input and checks for errors.\n",
    "    It makes sure the input is a valid number and that the two units belong to the same family.\n",
    "    \"\"\"\n",
    "\n",
    "    def __init__(self, unit_manager):\n",
    "        # We need the UnitManager to look up unit families\n",
    "        self.manager = unit_manager\n",
    "    \n",
    "    def parse(self, expression):\n",
    "        \"\"\"\n",
    "        Takes input like '10 mi to km' and splits it into the number, start unit, and end unit.\n",
    "        \"\"\"\n",
    "        # This smart pattern (regex) finds the number, the first unit, and the second unit.\n",
    "        pattern = r'(\\d*\\.?\\d+)\\s*([a-zA-Z]+)\\s+(to|in)\\s+([a-zA-Z]+)'\n",
    "        match = re.search(pattern, expression.strip(), re.IGNORECASE)\n",
    "        \n",
    "        if not match:\n",
    "            raise ValueError(\"Wrong format. Please use: <value> <unit1> to <unit2> (e.g., '10 mi to km')\")\n",
    "            \n",
    "        value = float(match.group(1))    # The number to convert\n",
    "        from_unit = match.group(2).lower() # The starting unit\n",
    "        to_unit = match.group(4).lower()   # The target unit\n",
    "\n",
    "        # Check 1: Find the family for both units\n",
    "        from_family = self.manager.get_family(from_unit)\n",
    "        to_family = self.manager.get_family(to_unit)\n",
    "        \n",
    "        if not from_family or not to_family:\n",
    "            raise ValueError(\"One or both units are not recognized.\")\n",
    "            \n",
    "        # Check 2: Make sure we aren't trying to convert miles to liters\n",
    "        if from_family != to_family:\n",
    "            raise ValueError(f\"You cannot convert between different unit families: {from_family} to {to_family}\")\n",
    "\n",
    "        # If all checks pass, we return the parsed parts\n",
    "        return value, from_unit, to_unit, from_family"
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
