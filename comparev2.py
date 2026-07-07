import xml.etree.ElementTree as ET
import xmlschema

def validate(xmlFile, xsdFile):
    schema = xmlschema.XMLSchema(xsdFile)

    if schema.is_valid(xmlFile):
        print(f"{xmlFile} is valid.")
        return True

    print(f"{xmlFile} is NOT valid.")
    for error in schema.iter_errors(xmlFile):
        print(error)
    return False

xsdFile = "Bill.XSD"

if not validate("BillOLD.XML", xsdFile):
    exit()

if not validate("BillNew.XML", xsdFile):
    exit()

tree1 = ET.parse("BillOLD.XML")
tree2 = ET.parse("BillNew.XML")

root1 = tree1.getroot()
root2 = tree2.getroot()

def compare(e1, e2):

    if e1.tag != e2.tag:
        print('TAG DIFFERENCE')
        print("Old :", e1.tag)
        print("New :", e2.tag)
        print()

    
    text1 = (e1.text or "").strip()
    text2 = (e2.text or "").strip()

    if text1 != text2:
        print('VALUE DIFFERNECE')
        print(e1.tag)
        print("Old :", text1)
        print("New :", text2)
        print()

    oldChildren={}
    newChildren={}

    for child in e1:
        oldChildren[child.tag]=child
    
    for child in e2:
        newChildren[child.tag]=child

    for key in oldChildren:
        if key in newChildren:
            compare(oldChildren[key], newChildren[key])
        else:
            print("Element missing in New:", key)
            print()


    for key in newChildren:
        if key not in oldChildren:
            print("Element missing in Old:", key)
            print()
        

compare(root1,root2)
