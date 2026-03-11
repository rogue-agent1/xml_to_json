#!/usr/bin/env python3
"""XML to JSON converter — zero deps (uses xml.etree)."""
import xml.etree.ElementTree as ET, json, sys

def xml_to_dict(elem):
    d={}
    if elem.attrib: d['@'+k]=v for k,v in elem.attrib.items()
    if elem.text and elem.text.strip(): d['#text']=elem.text.strip()
    for child in elem:
        cd=xml_to_dict(child)
        tag=child.tag
        if tag in d:
            if not isinstance(d[tag],list): d[tag]=[d[tag]]
            d[tag].append(cd)
        else: d[tag]=cd
    return d if d else (elem.text.strip() if elem.text and elem.text.strip() else None)

def xml_to_json(xml_string):
    root=ET.fromstring(xml_string)
    return {root.tag: xml_to_dict(root)}

def test():
    xml='<root><name>Alice</name><age>30</age><items><item>A</item><item>B</item></items></root>'
    r=xml_to_json(xml)
    assert r["root"]["name"]=="Alice"
    assert r["root"]["age"]=="30"
    assert isinstance(r["root"]["items"]["item"], list)
    print(json.dumps(r,indent=2)); print("All tests passed!")
if __name__=="__main__":
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f: print(json.dumps(xml_to_json(f.read()),indent=2))
    else: test()
