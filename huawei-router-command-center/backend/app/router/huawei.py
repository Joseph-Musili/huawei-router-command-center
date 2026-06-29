from __future__ import annotations
import hashlib, base64
import httpx
import xml.etree.ElementTree as ET
from dataclasses import dataclass

class HuaweiRouterError(RuntimeError): pass

def xml_to_dict(xml_text:str)->dict:
    root=ET.fromstring(xml_text)
    return {child.tag:(child.text or "") for child in root}

def dict_to_xml(data:dict)->str:
    root=ET.Element("request")
    for key,value in data.items(): ET.SubElement(root,key).text=str(value)
    return ET.tostring(root,encoding="unicode")

@dataclass
class HuaweiRouterClient:
    base_url:str
    username:str
    password:str
    verify_tls:bool=False
    timeout:int=10
    def __post_init__(self):
        self.base_url=self.base_url.rstrip("/")
        self.client=httpx.Client(base_url=self.base_url, timeout=self.timeout, verify=self.verify_tls, follow_redirects=True)
        self.csrf_token=None
    def close(self): self.client.close()
    def _get(self,path:str)->dict:
        response=self.client.get(path); response.raise_for_status(); return xml_to_dict(response.text)
    def _post(self,path:str,data:dict)->dict:
        headers={"Content-Type":"application/xml"}
        if self.csrf_token: headers["__RequestVerificationToken"]=self.csrf_token
        response=self.client.post(path,content=dict_to_xml(data),headers=headers)
        if token:=response.headers.get("__RequestVerificationToken"): self.csrf_token=token.split("#")[0]
        response.raise_for_status(); parsed=xml_to_dict(response.text)
        if parsed.get("code"): raise HuaweiRouterError(f"Router returned error {parsed['code']}")
        return parsed
    def login(self):
        ses=self._get("/api/webserver/SesTokInfo")
        session_id=ses.get("SesInfo","")
        self.csrf_token=ses.get("TokInfo")
        if session_id: self.client.headers.update({"Cookie":session_id})
        encoded=base64.b64encode(self.password.encode()).decode()
        try:
            return self._post("/api/user/login", {"Username":self.username,"Password":encoded,"password_type":"4"})
        except Exception:
            # Many models require a salted SHA-256 scheme; implement here after validating target hardware.
            digest=base64.b64encode(hashlib.sha256(self.password.encode()).digest()).decode()
            return self._post("/api/user/login", {"Username":self.username,"Password":digest,"password_type":"4"})
    def test_connection(self)->dict:
        self.login(); return self._get("/api/device/information")
    def get_snapshot(self)->dict:
        self.login()
        def safe(path):
            try:return self._get(path)
            except Exception:return {}
        return {
            "traffic":safe("/api/monitoring/traffic-statistics"),
            "signal":safe("/api/device/signal"),
            "status":safe("/api/monitoring/status"),
            "device":safe("/api/device/information"),
            "hosts":safe("/api/wlan/host-list"),
        }
    def reboot(self): self.login(); return self._post("/api/device/control",{"Control":1})
    def set_wifi_enabled(self,enabled:bool):
        self.login(); return self._post("/api/wlan/basic-settings",{"WifiEnable":1 if enabled else 0})
    def sms_list(self): self.login(); return self._post("/api/sms/sms-list",{"PageIndex":1,"ReadCount":50,"BoxType":1,"SortType":0,"Ascending":0,"UnreadPreferred":0})
    def sms_send(self,phone:str,message:str): self.login(); return self._post("/api/sms/send-sms",{"Index":-1,"Phones":phone,"Sca":"","Content":message,"Length":len(message),"Reserved":1,"Date":-1})
