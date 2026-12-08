from backend.src.prescription_parser import Prescription_Parser
import pytest

@pytest.fixture
def doc_maria():
    document_1 = '''
    Dr John Smith, M.D
    2 Non-Important Street,
    New York. Phane (900)-111-2222

    Name: Marta Sharapova Date: 5/11/2022

    Address: 9 tennis court, new Russia, DC

    Prednisone 20 mg
    Lialda 2.4 gram

    Directions:
    Prednisone, Taper 5 mg every 3 days,

    Finish in 2.5 weeks
    Lialda - take 2 pill everyday for 1 month

    Refill: 2 times'''
    return Prescription_Parser(document_1)

@pytest.fixture
def doc_virat():
    document_2 = '''
    Dr John Smith, M.D

2 Non-Important street,
New York, Phone (000)-121-229>

Name:  Virat Kohli Date: 2/05/2022

Address: 2 cricket blvd, New Delhi

Omeprazole 40 meg

Directions: Use two tablets daily for three months

Refill: 3 times
'''
    return Prescription_Parser(document_2)

@pytest.fixture
def doc_empty():
    document_3 = ''
    return Prescription_Parser(document_3)


def test_get_name(doc_maria,doc_virat,doc_empty):
    assert doc_maria.get_field('patient_name') == 'Marta Sharapova'
    assert doc_virat.get_field('patient_name') == 'Virat Kohli'
    assert doc_empty.get_field('patient_name') == None

def test_get_address(doc_maria,doc_virat,doc_empty):
    assert doc_maria.get_field('patient_address') == '9 tennis court, new Russia, DC'
    assert doc_virat.get_field('patient_address') == '2 cricket blvd, New Delhi'
    assert doc_empty.get_field('patient_address') == None

def test_get_medication(doc_maria,doc_virat,doc_empty):
    assert doc_maria.get_field('patient_medicine') == 'Prednisone 20 mg\n    Lialda 2.4 gram'
    assert doc_virat.get_field('patient_medicine') == 'Omeprazole 40 meg'
    assert doc_empty.get_field('patient_medicine') == None

def test_get_directions(doc_maria,doc_virat,doc_empty):
    assert doc_maria.get_field('patient_direction') == 'Prednisone, Taper 5 mg every 3 days,\n\n    Finish in 2.5 weeks\n    Lialda - take 2 pill everyday for 1 month'
    assert doc_virat.get_field('patient_direction') == 'Use two tablets daily for three months'
    assert doc_empty.get_field('patient_direction') == None

def test_get_refill(doc_maria,doc_virat,doc_empty):
    assert doc_maria.get_field('patient_refill') == '2'
    assert doc_virat.get_field('patient_refill') == '3'
    assert doc_empty.get_field('patient_refill') == None