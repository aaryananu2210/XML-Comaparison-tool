# XML Difference Checker

A Python utility that:

- Validates XML files against an XSD schema.
- Recursively compares two XML documents.
- Detects tag differences.
- Detects text/value differences.
- Reports missing elements in either XML.

## Technologies
- Python
- xml.etree.ElementTree
- xmlschema

## Usage

1. Install dependencies:
   pip install xmlschema

2. Place:
   - BillOLD.XML
   - BillNew.XML
   - Bill.XSD

3. Run:
   python comparev2.py