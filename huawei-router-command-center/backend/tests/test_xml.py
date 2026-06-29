from app.router.huawei import xml_to_dict, dict_to_xml
def test_xml_helpers():
    assert xml_to_dict("<response><a>1</a></response>")=={"a":"1"}
    assert "<a>1</a>" in dict_to_xml({"a":1})
