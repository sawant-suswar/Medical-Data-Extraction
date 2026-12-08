import pytest
from backend.src.patient_details_parser import  Patient_Details_Parser

@pytest.fixture
def doc_1():
    doc = '''
    17/12/2020

Patient Medical Record

Patient Information Birth Date

Kathy Crawford May 6 1972

(737) 988-0851 Weight’

9264 Ash Dr 95

New York City, 10005 ‘

United States Height
190

In Casc of Emergency
ee ee

Simeone Crawford 9266 Ash Dr

New York City, New York, 10005
Home phone United States
(990) 375-4621

Work phone
Genera! Medical History

ee

i ee LE A

a

Chicken Pox (Varicella): Measies:

IMMUNE IMMUNE

Have you had the Hepatitis B vaccination?

No

List any Medical Problems (asthma, seizures, headaches):

Migraine
'''
    return Patient_Details_Parser(doc)

@pytest.fixture
def doc_2():
    doc = '''
    17/12/2020

Patient Medical Record

Patient Information Birth Date

Jerry Lucas May 2 1998

(279) 920-8204 . Weight:

4218 Wheeler Ridge Dr 57

Buffalo, New York, 14201 Height:

United States gnt
170

In Case of Emergency
meee

Joe Lucas 4218 Wheeler Ridge Dr
Buffalo, New York, 14201
Home phone . United States
Work phone

General Medical History

Chicken Pox (Varicelia): Measles:

IMMUNE NOT IMMUNE

Have you had the Hepatitis B vaccination?

“Yes

List any Medical Problems (asthma, seizures, headaches):
N/A
'''
    return Patient_Details_Parser(doc)

def test_get_patient_name(doc_1,doc_2):
    assert doc_1.get_field('patient_name') == 'Kathy Crawford'
    assert doc_2.get_field('patient_name') == 'Jerry Lucas'

def test_get_patient_number(doc_1,doc_2):
    assert doc_1.get_field('patient_number') == '(737) 988-0851'
    assert doc_2.get_field('patient_number') == '(279) 920-8204'

def test_get_patient_vaccination(doc_1,doc_2):
    assert doc_1.get_field('patient_vaccination') == 'No'
    assert doc_2.get_field('patient_vaccination') == 'Yes'

def test_get_patient_medical_history(doc_1,doc_2):
    assert doc_1.get_field('patient_problems') == 'Migraine'
    assert doc_2.get_field('patient_problems') == 'N/A'