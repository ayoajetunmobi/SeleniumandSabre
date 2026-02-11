from fastapi import FastAPI, HTTPException
from typing import List, Optional
from pydantic import BaseModel, Field
from enum import Enum,IntEnum,StrEnum 
from fastapi.middleware.cors import CORSMiddleware
import requests
import xmltodict
import json 
# for printing the dictionary nicely
import xml.etree.ElementTree as ET
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from seleniumapp import Get_Related_Data, GetPost, TrendingData



app = FastAPI()

class link_form(BaseModel):
    href: str = Field(min_length=1, max_length=100)

class cars_search(BaseModel):
    iatacode: str = Field(min_length=3, max_length=100)
    pickdate: str = Field(min_length=1, max_length=100)
    recdate: str = Field(min_length=1, max_length=100)

   

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # max_age=""
)

class BaseUser(BaseModel):
    hotelname:str = Field(..., max_length=300)
    country:str = Field(...,  max_length=300)
    iatacode:str= Field(...,max_length=300)


class BaseHotel(BaseModel):
    city:str = Field(..., max_length=300)
    country:str = Field(...,  max_length=300)

# A sample SOAP URL (e.g., a public weather service)
SOAP_URL = "https://webservices.cert.platform.sabre.com/websvc" 
@app.post("/send-soap-request/")
async def main(payload:BaseUser):
    print(payload.iatacode)
    # Sample SOAP request body
    soap_body = """<?xml version="1.0" encoding="UTF-8"?>
        <SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/">
        <SOAP-ENV:Header>
                <eb:MessageHeader xmlns:eb="http://www.ebxml.org/namespaces/messageHeader"  eb:version="1">
                        <eb:From>
                                <eb:PartyId>Client</eb:PartyId>
                        </eb:From>
                        <eb:To>
                                <eb:PartyId>SWS</eb:PartyId>
                        </eb:To>
                        <eb:CPAId>WD4H</eb:CPAId>
                        <eb:ConversationId>1234</eb:ConversationId>
                        <eb:Service>Session</eb:Service>
                        <eb:Action>TokenCreateRQ</eb:Action>
                        <eb:MessageData>
                                <eb:MessageId>1234</eb:MessageId>
                                <eb:Timestamp>2025-12-01T00:00:00</eb:Timestamp>
                        </eb:MessageData>
                </eb:MessageHeader>
                <wsse:Security xmlns:wsse="http://schemas.xmlsoap.org/ws/2002/12/secext">
                        <wsse:UsernameToken> 
                                <wsse:Username>716035</wsse:Username>
                                <wsse:Password>WS90WS90</wsse:Password>
                                <Organization>WD4H</Organization>
                                <Domain>AA</Domain>
                        </wsse:UsernameToken>
                </wsse:Security>
        </SOAP-ENV:Header>
        <SOAP-ENV:Body>
                <sws:TokenCreateRQ xmlns:sws="http://webservices.sabre.com" Version="1.0.0"/>
        </SOAP-ENV:Body>
        </SOAP-ENV:Envelope>"""

    headers = {
        "Content-Type": "text/xml; charset=utf-8",
    }

    try:
        response =requests.post(SOAP_URL, data=soap_body, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses
    except requests.exceptions.RequestException as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
    
    root = ET.fromstring(response.content)
    namespaces={
        'SOAP-ENV': "http://schemas.xmlsoap.org/soap/envelope/",
        'wsse': "http://schemas.xmlsoap.org/ws/2002/12/secext"
    }
    title_element = root.find('.//wsse:Security', namespaces=namespaces)
    mytoken= title_element.find('wsse:BinarySecurityToken', namespaces=namespaces).text
    print(mytoken)
    
    Get_Avail_Flight_RQ = f"""  <SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    <SOAP-ENV:Header>
        <eb:MessageHeader eb:version="4.0.0" xmlns:eb="http://www.ebxml.org/namespaces/messageHeader">
            <eb:From>
                <eb:PartyId>1900</eb:PartyId>
            </eb:From>
            <eb:To>
                <eb:PartyId>webservices.sabre.com</eb:PartyId>
            </eb:To>
            <eb:CPAId>WD4H</eb:CPAId>
            <eb:ConversationId>1234</eb:ConversationId>
            <eb:Action>GetHotelAvailRQ</eb:Action>
            <eb:MessageData>
                <eb:MessageId>3765259766927141540</eb:MessageId>
                <eb:Timestamp>2025-12-18T21:18:12</eb:Timestamp>
                <eb:TimeToLive>2015-05-12T13:23:00Z</eb:TimeToLive>
            </eb:MessageData>
        </eb:MessageHeader>
        <wsse:Security xmlns:wsse="http://schemas.xmlsoap.org/ws/2002/12/secext">
            <wsse:BinarySecurityToken>{mytoken}</wsse:BinarySecurityToken>
        </wsse:Security>
    </SOAP-ENV:Header>
    <SOAP-ENV:Body>
        <GetHotelAvailRQ xmlns="http://services.sabre.com/hotel/avail/v5_0_0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="5.0.0" xsi:schemaLocation="http://services.sabre.com/hotel/avail/v5_0_0 GetHotelAvailRQ_v5.0.0.xsd">
            <!-- POS tag can be used in place of calling ContextChangeLLSRQ - availability will be done assuming you've already AAAed into the PCC in the Source // @PseudoCityCode -->
           
            <SearchCriteria OffSet="1" PageSize="40" SortBy="NegotiatedRateAvailability" SortOrder="ASC" TierLabels="true" RateDetailsInd="true">
                <GeoSearch>
                    <GeoRef Radius="13.5" UOM="KM" LenientSearch="false">
                        <RefPoint Value="{payload.iatacode}" ValueContext="CODE" RefPointType="6" />
                    </GeoRef>
                </GeoSearch>
                <RateInfoRef CurrencyCode="USD" BestOnly="4" PrepaidQualifier="IncludePrepaid" RefundableOnly="false" ConvertedRateInfoOnly="true" TravellerCountry="US" ApplyGovernmentPerDiem="false" SplitDescriptions="false">
                    <StayDateTimeRange StartDate="2026-01-10" EndDate="2026-01-30" />
                    <Rooms>
                        <Room Index="1" Adults="1" Children="1">
                            <ChildAges>1</ChildAges>
                        </Room>
                    </Rooms>
                    <RatePlanCandidates ExactMatchOnly="false">
                        <RatePlanCandidate RatePlanCode="IBM"/>
                    </RatePlanCandidates>
                </RateInfoRef>
                <ImageRef Type="ORIGINAL" CategoryCode="2" LanguageCode="AA"/>
            </SearchCriteria>
            <TPAExtensions>
                <auto-generated_for_wildcard/>
            </TPAExtensions>
        </GetHotelAvailRQ>
    </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
        """
    try:
        flights =requests.post(SOAP_URL, data=Get_Avail_Flight_RQ, headers=headers)
        flights.raise_for_status()  # Raise an error for bad responses

    except requests.exceptions.RequestException as e:
        print(e,"error here")

        raise HTTPException(status_code=500, detail=str(e))

    # root = ET.fromstring(flights.content)

    # print(title_element)


    # # Parse the XML response
    # response_dict = xmltodict.parse(response.content)
    response_flight = xmltodict.parse(flights.content)

    print(json.dumps(response_flight, indent=4))

    client_res=json.dumps(response_flight, indent=4)
    return client_res

    # For demonstration, print the dictionary nicely
    #print(json.dumps(response_dict, indent=4))

    # return response_dict
    # return {"message": "Hello World"}



@app.post("/getHotels")
async def main(payload:BaseHotel):
    print(payload.country)
    # Sample SOAP request body
    soap_body = """<?xml version="1.0" encoding="UTF-8"?>
        <SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/">
        <SOAP-ENV:Header>
                <eb:MessageHeader xmlns:eb="http://www.ebxml.org/namespaces/messageHeader"  eb:version="1">
                        <eb:From>
                                <eb:PartyId>Client</eb:PartyId>
                        </eb:From>
                        <eb:To>
                                <eb:PartyId>SWS</eb:PartyId>
                        </eb:To>
                        <eb:CPAId>WD4H</eb:CPAId>
                        <eb:ConversationId>1234</eb:ConversationId>
                        <eb:Service>Session</eb:Service>
                        <eb:Action>TokenCreateRQ</eb:Action>
                        <eb:MessageData>
                                <eb:MessageId>1234</eb:MessageId>
                                <eb:Timestamp>2025-12-01T00:00:00</eb:Timestamp>
                        </eb:MessageData>
                </eb:MessageHeader>
                <wsse:Security xmlns:wsse="http://schemas.xmlsoap.org/ws/2002/12/secext">
                        <wsse:UsernameToken> 
                                <wsse:Username>716035</wsse:Username>
                                <wsse:Password>WS90WS90</wsse:Password>
                                <Organization>WD4H</Organization>
                                <Domain>AA</Domain>
                        </wsse:UsernameToken>
                </wsse:Security>
        </SOAP-ENV:Header>
        <SOAP-ENV:Body>
                <sws:TokenCreateRQ xmlns:sws="http://webservices.sabre.com" Version="1.0.0"/>
        </SOAP-ENV:Body>
        </SOAP-ENV:Envelope>"""

    headers = {
        "Content-Type": "text/xml; charset=utf-8",
    }

    try:
        response =requests.post(SOAP_URL, data=soap_body, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses
    except requests.exceptions.RequestException as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
    
    root = ET.fromstring(response.content)
    namespaces={
        'SOAP-ENV': "http://schemas.xmlsoap.org/soap/envelope/",
        'wsse': "http://schemas.xmlsoap.org/ws/2002/12/secext"
    }
    title_element = root.find('.//wsse:Security', namespaces=namespaces)
    mytoken= title_element.find('wsse:BinarySecurityToken', namespaces=namespaces).text
    print(mytoken)
    
    Get_Avail_Flight_RQ = f"""  <SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
    <SOAP-ENV:Header>
        <eb:MessageHeader eb:version="4.0.0" xmlns:eb="http://www.ebxml.org/namespaces/messageHeader">
            <eb:From>
                <eb:PartyId>1900</eb:PartyId>
            </eb:From>
            <eb:To>
                <eb:PartyId>webservices.sabre.com</eb:PartyId>
            </eb:To>
            <eb:CPAId>WD4H</eb:CPAId>
            <eb:ConversationId>1234</eb:ConversationId>
            <eb:Action>GetHotelAvailRQ</eb:Action>
            <eb:MessageData>
                <eb:MessageId>3765259766927141540</eb:MessageId>
                <eb:Timestamp>2025-12-18T21:18:12</eb:Timestamp>
                <eb:TimeToLive>2015-05-12T13:23:00Z</eb:TimeToLive>
            </eb:MessageData>
        </eb:MessageHeader>
        <wsse:Security xmlns:wsse="http://schemas.xmlsoap.org/ws/2002/12/secext">
            <wsse:BinarySecurityToken>{mytoken}</wsse:BinarySecurityToken>
        </wsse:Security>
    </SOAP-ENV:Header>
    <SOAP-ENV:Body>
        <GetHotelAvailRQ xmlns="http://services.sabre.com/hotel/avail/v5_0_0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="5.0.0" xsi:schemaLocation="http://services.sabre.com/hotel/avail/v5_0_0 GetHotelAvailRQ_v5.0.0.xsd">
            <!-- POS tag can be used in place of calling ContextChangeLLSRQ - availability will be done assuming you've already AAAed into the PCC in the Source // @PseudoCityCode -->
           
            <SearchCriteria OffSet="1" PageSize="40" SortBy="NegotiatedRateAvailability" SortOrder="ASC" TierLabels="true" RateDetailsInd="true">
                <GeoSearch>
                    <GeoRef Radius="13.5" UOM="KM" RestrictSearchToCountry="{payload.country}" LenientSearch="false">
                        <AddressRef City="{payload.city}" CountryCode="{payload.country}" />
                    </GeoRef>
                </GeoSearch>
                <RateInfoRef CurrencyCode="USD" BestOnly="4" PrepaidQualifier="IncludePrepaid" RefundableOnly="false" ConvertedRateInfoOnly="true" TravellerCountry="US" ApplyGovernmentPerDiem="false" SplitDescriptions="false">
                    <StayDateTimeRange StartDate="2026-01-29" EndDate="2026-02-30" />
                    <Rooms>
                        <Room Index="1" Adults="1" Children="1">
                            <ChildAges>1</ChildAges>
                        </Room>
                    </Rooms>
                    <RatePlanCandidates ExactMatchOnly="false">
                        <RatePlanCandidate RatePlanCode="IBM"/>
                    </RatePlanCandidates>
                </RateInfoRef>
                <ImageRef Type="ORIGINAL" CategoryCode="2" LanguageCode="AA"/>
            </SearchCriteria>
            <TPAExtensions>
                <auto-generated_for_wildcard/>
            </TPAExtensions>
        </GetHotelAvailRQ>
    </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
        """
    try:
        flights =requests.post(SOAP_URL, data=Get_Avail_Flight_RQ, headers=headers)
        flights.raise_for_status()  # Raise an error for bad responses

    except requests.exceptions.RequestException as e:
        print(e,"error here")

        raise HTTPException(status_code=500, detail=str(e))

    # root = ET.fromstring(flights.content)

    # print(title_element)


    # # Parse the XML response
    # response_dict = xmltodict.parse(response.content)
    response_flight = xmltodict.parse(flights.content)

    print(json.dumps(response_flight, indent=4))

    client_res=json.dumps(response_flight, indent=4)
    return client_res

    # For demonstration, print the dictionary nicely
    #print(json.dumps(response_dict, indent=4))

    # return response_dict
    # return {"message": "Hello World"}


@app.get("/getHotelsImg/{code}")
async def getHotelImgs(code:str):
    # Sample SOAP request body
    soap_body = """<?xml version="1.0" encoding="UTF-8"?>
        <SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/">
        <SOAP-ENV:Header>
                <eb:MessageHeader xmlns:eb="http://www.ebxml.org/namespaces/messageHeader"  eb:version="1">
                        <eb:From>
                                <eb:PartyId>Client</eb:PartyId>
                        </eb:From>
                        <eb:To>
                                <eb:PartyId>SWS</eb:PartyId>
                        </eb:To>
                        <eb:CPAId>WD4H</eb:CPAId>
                        <eb:ConversationId>1234</eb:ConversationId>
                        <eb:Service>Session</eb:Service>
                        <eb:Action>TokenCreateRQ</eb:Action>
                        <eb:MessageData>
                                <eb:MessageId>1234</eb:MessageId>
                                <eb:Timestamp>2025-12-01T00:00:00</eb:Timestamp>
                        </eb:MessageData>
                </eb:MessageHeader>
                <wsse:Security xmlns:wsse="http://schemas.xmlsoap.org/ws/2002/12/secext">
                        <wsse:UsernameToken> 
                                <wsse:Username>716035</wsse:Username>
                                <wsse:Password>WS90WS90</wsse:Password>
                                <Organization>WD4H</Organization>
                                <Domain>AA</Domain>
                        </wsse:UsernameToken>
                </wsse:Security>
        </SOAP-ENV:Header>
        <SOAP-ENV:Body>
                <sws:TokenCreateRQ xmlns:sws="http://webservices.sabre.com" Version="1.0.0"/>
        </SOAP-ENV:Body>
        </SOAP-ENV:Envelope>"""

    headers = {
        "Content-Type": "text/xml; charset=utf-8",
    }

    try:
        response =requests.post(SOAP_URL, data=soap_body, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses
    except requests.exceptions.RequestException as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
    
    root = ET.fromstring(response.content)
    namespaces={
        'SOAP-ENV': "http://schemas.xmlsoap.org/soap/envelope/",
        'wsse': "http://schemas.xmlsoap.org/ws/2002/12/secext"
    }
    title_element = root.find('.//wsse:Security', namespaces=namespaces)
    mytoken= title_element.find('wsse:BinarySecurityToken', namespaces=namespaces).text
    print(mytoken)
    
    Get_Avail_Flight_RQ = f"""  
    <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:sec="http://schemas.xmlsoap.org/ws/2002/12/secext" xmlns:mes="http://www.ebxml.org/namespaces/messageHeader" xmlns:v2="http://services.sabre.com/hotel/media/v2">
        <soapenv:Header>
            <sec:Security>
                <sec:BinarySecurityToken>{mytoken}</sec:BinarySecurityToken>
            </sec:Security>
            <mes:MessageHeader mes:id="12345" mes:version="2.0.0">
                <mes:From>
                    <!--1 or more repetitions:-->
                    <mes:PartyId>Client</mes:PartyId>
                </mes:From>
                <mes:To>
                    <!--1 or more repetitions:-->
                    <mes:PartyId>webservices.sabre.com</mes:PartyId>
                </mes:To>
                <mes:CPAId>WD4H</mes:CPAId>
                <mes:ConversationId>1234</mes:ConversationId>
                <mes:Service>Request</mes:Service>
                <mes:Action>GetHotelMediaRQ</mes:Action>
                <mes:MessageData>
                    <mes:MessageId>12345678</mes:MessageId>
                    <mes:Timestamp>2026-01-04T00:00:00</mes:Timestamp>
                </mes:MessageData>
                <!--Zero or more repetitions:-->
                <mes:Description xml:lang="en">?</mes:Description>
                <!--You may enter ANY elements at this point-->
            </mes:MessageHeader>
        </soapenv:Header>
        <soapenv:Body>
           <GetHotelMediaRQ xmlns="http://services.sabre.com/hotel/media/v2" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" version="2.0.0" xsi:schemaLocation="http://services.sabre.com/hotel/media/v2 GetHotelMediaRQ_V2.xsd">
                <HotelRefs>
                    <HotelRef HotelCode="{code}" CodeContext="Sabre"/>
                </HotelRefs>
                <MediaRef MaxItems="5">
                    <MediaTypes>
                        <Images>
                            <Image Type="ORIGINAL"/>
                        </Images>
                        <PanoramicMedias>
                            <PanoramicMedia Type="HD360"/>
                        </PanoramicMedias>
                        <Videos>
                            <Video Type="VIDEO360"/>
                        </Videos>
                    </MediaTypes>
                    <AdditionalInfo>
                        <Info Type="CAPTION">true</Info>
                    </AdditionalInfo>
                    <Languages>
                        <Language Code="EN"/>
                    </Languages>
                </MediaRef>
            </GetHotelMediaRQ>
        </soapenv:Body>
    </soapenv:Envelope>
    """
    try:
        flights =requests.post(SOAP_URL, data=Get_Avail_Flight_RQ, headers=headers)
        flights.raise_for_status()  # Raise an error for bad responses

    except requests.exceptions.RequestException as e:
        print(e,"error here")

        raise HTTPException(status_code=500, detail=str(e))

    # root = ET.fromstring(flights.content)

    # print(title_element)


    # # Parse the XML response
    # response_dict = xmltodict.parse(response.content)
    response_flight = xmltodict.parse(flights.content)

    print(json.dumps(response_flight, indent=4))

    client_res=json.dumps(response_flight, indent=4)
    return client_res

    # For demonstration, print the dictionary nicely
    #print(json.dumps(response_dict, indent=4))

    # return response_dict
    # return {"message": "Hello World"}

@app.get("/getTrending/{arg}")
async def getTrending(arg: str):
    if arg == "trending":
        data_goten = await TrendingData()
        return {"message": data_goten} 
  
    data_goten = await Get_Related_Data(arg)
    return {"message": data_goten}
    

@app.get("/getPost/{ahref}")
async def getPost(ahref:str):
    href=str(ahref).replace("$","/")
    if str(href).startswith("https"):
        pass
    else:
        href= "https://edition.cnn.com"+href
    print(href)
    data = await GetPost(href)
    return {"message":data}

@app.post("/getcars")
async def getcars(query:cars_search):
    print(query)
    get_token = f"""
        <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:sec="http://schemas.xmlsoap.org/ws/2002/12/secext" xmlns:mes="http://www.ebxml.org/namespaces/messageHeader" xmlns:ns="http://www.opentravel.org/OTA/2002/11">
            <soapenv:Header>
                <sec:Security>
                    <!--Optional:-->
                    <sec:UsernameToken>
                        <!--Optional:-->
                        <sec:Username>716035</sec:Username>
                        <!--Optional:-->
                        <sec:Password>WS90WS90</sec:Password>
                        <!--Optional:-->
                        <Organization>WD4H</Organization>
                        <!--Optional:-->
                        <Domain>AA</Domain>
                    </sec:UsernameToken>
                </sec:Security>
                <mes:MessageHeader mes:id="1" mes:version="1.0">
                    <mes:From>
                        <!--1 or more repetitions:-->
                        <mes:PartyId mes:type="urn:x12.org:IO5:01">99999</mes:PartyId>
                
                    </mes:From>
                    <mes:To>
                        <!--1 or more repetitions:-->
                        <mes:PartyId mes:type="urn:x12.org:IO5:01">123123</mes:PartyId>
                    </mes:To>
                    <mes:CPAId>WD4H</mes:CPAId>
                    <mes:ConversationId>webservices.support@sabre.com</mes:ConversationId>
                    <mes:Service mes:type="OTA">SessionCreateRQ</mes:Service>
                    <mes:Action>SessionCreateRQ</mes:Action>
                    <mes:MessageData>
                        <mes:MessageId>1000</mes:MessageId>
                        <mes:Timestamp>2026-01-29T00:00:00Z</mes:Timestamp>
                    </mes:MessageData>
                </mes:MessageHeader>
            </soapenv:Header>
            <soapenv:Body>
                <ns:SessionCreateRQ returnContextID="true" Version="2.0">
                    <ns:POS>
                        <ns:Source PseudoCityCode="WD4H"/>
                    </ns:POS>
                </ns:SessionCreateRQ>
            </soapenv:Body>
        </soapenv:Envelope>
    """

    headers = {
        "Content-Type": "text/xml; charset=utf-8",
    }

    try:
        response =requests.post(SOAP_URL, data=get_token, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses
    except requests.exceptions.RequestException as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))
    
    root = ET.fromstring(response.content)
    namespaces={
        'SOAP-ENV': "http://schemas.xmlsoap.org/soap/envelope/",
        'wsse': "http://schemas.xmlsoap.org/ws/2002/12/secext"
    }
    title_element = root.find('.//wsse:Security', namespaces=namespaces)
    mytoken= title_element.find('wsse:BinarySecurityToken', namespaces=namespaces).text

    get_cars_data = f"""
    <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:sec="http://schemas.xmlsoap.org/ws/2002/12/secext" xmlns:mes="http://www.ebxml.org/namespaces/messageHeader" xmlns:v2="http://services.sabre.com/car/avail/v2">
        <soapenv:Header>
            <sec:Security>
                <sec:BinarySecurityToken> {mytoken} </sec:BinarySecurityToken>
            </sec:Security>
            <mes:MessageHeader mes:id="12345" mes:version="2.0.0">
                <mes:From>
                    <!--1 or more repetitions:-->
                    <mes:PartyId>Client</mes:PartyId>
                </mes:From>
                <mes:To>
                    <mes:PartyId>WEB</mes:PartyId>
                </mes:To>
                <mes:CPAId>WD4H</mes:CPAId>
                <mes:ConversationId>123456789</mes:ConversationId>
                <mes:Service mes:type="?">Session</mes:Service>
                <mes:Action>GetVehAvailRQ</mes:Action>
                <mes:MessageData>
                    <mes:MessageId>123456</mes:MessageId>
                    <mes:Timestamp>2026-02-11T00:00:00</mes:Timestamp>
                </mes:MessageData>
            </mes:MessageHeader>
        </soapenv:Header>
        <soapenv:Body>
            <v2:GetVehAvailRQ version="2.0.0">
                <v2:POS>
                <v2:Source PseudoCityCode="WD4H"/>
                </v2:POS>
                <v2:SearchCriteria PickUpDate="{query.pickdate}" PickUpTime="08:15" ReturnDate="{query.recdate}" ReturnTime="08:15" SortOrder="ASC">
                    <v2:AirportRef>
                        <v2:PickUpLocation LocationCode="{query.iatacode}"/>
                        <!--  <v2:ReturnLocation LocationCode="ABI"/>  -->
                    </v2:AirportRef>
                    <v2:RatePrefs CurrencyCode="USD" ConvertedRateInfoOnly="true" SupplierCurrencyOnly="false">         
                    </v2:RatePrefs>
                    <v2:LocPolicyRef Include="true"/>
                    <v2:ImageRef>
                    <v2:Image Type="ORIGINAL"/>
                    </v2:ImageRef>
                </v2:SearchCriteria>
            </v2:GetVehAvailRQ>
        </soapenv:Body>
    </soapenv:Envelope>
    """
    try:
        get_cars__ =requests.post(SOAP_URL, data=get_cars_data, headers=headers)
        get_cars__.raise_for_status()  # Raise an error for bad responses
    except requests.exceptions.RequestException as e:
        print(e,"error here")
        raise HTTPException(status_code=500, detail=str(e))
    
    response_flight = xmltodict.parse(get_cars__.content)
    client_res=json.dumps(response_flight, indent=4)

    print(client_res)
    return client_res

