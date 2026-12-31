
import xml.etree.ElementTree as ET

def generate_xml(data):

    root = ET.Element("RoadConfiguration")

    ET.SubElement(
        root,
        "ProjectName"
    ).text = data["project_name"]

    ET.SubElement(
        root,
        "RoadType"
    ).text = data["road_type"]

    ET.SubElement(
        root,
        "NumberOfLanes"
    ).text = str(data["number_of_lanes"])

    ET.SubElement(
        root,
        "CarriagewayWidth"
    ).text = str(data["carriageway_width"])

    ET.SubElement(
        root,
        "ShoulderLeft"
    ).text = str(data["shoulder_left"])

    ET.SubElement(
        root,
        "ShoulderRight"
    ).text = str(data["shoulder_right"])

    tree = ET.ElementTree(root)

    ET.indent(tree, space="    ")

    xml_string = ET.tostring(
        root,
        encoding="unicode"
    )

    return xml_string

def validate_xml(xml_string):

    try:

        ET.fromstring(xml_string)

        return {
            "valid": True,
            "message": "XML structure is valid"
        }

    except ET.ParseError as error:

        return {
            "valid": False,
            "message": str(error)
        }