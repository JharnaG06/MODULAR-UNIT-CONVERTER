{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ae604a24-1c2f-4566-b6ee-bcb83a93ba61",
   "metadata": {},
   "outputs": [],
   "source": [
    "# config_manager.py\n",
    "import json\n",
    "import os\n",
    "\n",
    "class UnitManager:\n",
    "    \"\"\"\n",
    "    This class handles all the data about units.\n",
    "    It knows which family (Distance, Volume) each unit belongs to.\n",
    "    \"\"\"\n",
    "    \n",
    "    FILE_NAME = \"config.json\"\n",
    "    \n",
    "    def __init__(self):\n",
    "        self.conversion_data = self._load_data()\n",
    "        self.unit_map = self._create_unit_map()\n",
    "\n",
    "    def _load_data(self):\n",
    "        \"\"\"Tries to open and read the config.json file safely.\"\"\"\n",
    "        try:\n",
    "            with open(self.FILE_NAME, 'r') as f:\n",
    "                return json.load(f)\n",
    "        except (FileNotFoundError, json.JSONDecodeError):\n",
    "            # Important for Reliability: if the file is missing or corrupted, we print a warning\n",
    "            print(f\"WARNING: Could not load data from {self.FILE_NAME}. Using default minimal data.\")\n",
    "            return {} # Return an empty dictionary to prevent crashing\n",
    "        \n",
    "    def _create_unit_map(self):\n",
    "        \"\"\"Creates a simple map to quickly find a unit's family (Distance/Volume).\"\"\"\n",
    "        unit_map = {}\n",
    "        for family, data in self.conversion_data.items():\n",
    "            for unit_name, unit_info in data['units'].items():\n",
    "                # Store both the full name ('meter') and the abbreviation ('m')\n",
    "                unit_map[unit_name.lower()] = family\n",
    "                unit_map[unit_info['abbr'].lower()] = family\n",
    "        return unit_map\n",
    "\n",
    "    def get_family(self, unit_name):\n",
    "        \"\"\"Tells us if the unit is 'Distance', 'Volume', etc.\"\"\"\n",
    "        return self.unit_map.get(unit_name.lower())\n",
    "\n",
    "    def get_ratio_to_base(self, family, unit_name):\n",
    "        \"\"\"\n",
    "        Gives the ratio (number) needed to convert this unit to the family's base unit (e.g., meters).\n",
    "        Example: The ratio for 'kilometer' is 1000.0.\n",
    "        \"\"\"\n",
    "        data = self.conversion_data.get(family, {}).get('units', {})\n",
    "        \n",
    "        # We check both by name and abbreviation again\n",
    "        for u_name, u_data in data.items():\n",
    "            if u_data['abbr'].lower() == unit_name.lower() or u_name.lower() == unit_name.lower():\n",
    "                 return u_data['ratio_to_base']\n",
    "                 \n",
    "        raise ValueError(f\"Unit '{unit_name}' not found in family '{family}'.\")"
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
