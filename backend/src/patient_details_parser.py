from generic_parser import Generic_Parser
import re

class Patient_Details_Parser(Generic_Parser):
    def __init__(self,text):
        super().__init__(text)

    def parse(self):
        data={
            'patient name':self.get_field('patient_name'),
            'patient number':self.get_field('patient_number'),
            'is patient hepatitis B vaccinated?':self.get_field('patient_vaccination'),
            'patient medical problems':self.get_field('patient_problems')
        }
        return data

    def get_field(self,field_name):
        pattern = {
            'patient_name':{'pattern':'Date(.*)(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sep|Oct|Nov|Dec)','flags':re.DOTALL},
            'patient_number':{'pattern':r'\(\d{3}\)\s\d{3}-\d{4}','flags':0},
            'patient_vaccination':{'pattern':r'Have you had the Hepatitis B vaccination\?.*(Yes|No)','flags':re.DOTALL},
            'patient_problems':{'pattern':r'List any Medical Problems \(asthma, seizures, headaches\):(.*)','flags':re.DOTALL}
        }
        if self.text != None:
            if field_name in pattern:
                obj = pattern[field_name]
                match = re.findall(obj['pattern'], self.text, flags=obj['flags'])
                return match[0].strip()

if __name__=='__main__':
    patient_details = '''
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

Migraine'''
    pdp = Patient_Details_Parser(patient_details)
    print(pdp.parse())