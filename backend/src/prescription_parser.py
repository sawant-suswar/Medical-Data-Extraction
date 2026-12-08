from generic_parser import Generic_Parser
import re

class Prescription_Parser(Generic_Parser):
    def __init__(self,text):
        super().__init__(text)

    def parse(self):
        data = {
        'patient_name' : self.get_field('patient_name'),
        'address' : self.get_field('patient_address'),
        'medicine' : self.get_field('patient_medicine'),
        'directions' : self.get_field('patient_direction'),
        'refill' : self.get_field('patient_refill')
        }
        return data

    def get_field(self,field_name):
        pattern = {
            'patient_name' : {'pattern' :'Name:(.*)Date:','flags':0},
            'patient_address' : {'pattern' :'Address:(.*)\n' ,'flags':0},
            'patient_medicine' : {'pattern' :'Address:[^\n]*(.*)Directions:' ,'flags':re.DOTALL},
            'patient_direction' : {'pattern':'Directions:(.*)Refill', 'flags':re.DOTALL},
            'patient_refill' : {'pattern':'Refill:(.*)times', 'flags':0}
        }
        if self.text != '':
            if field_name in pattern:
                obj = pattern[field_name]
                match = re.findall(obj['pattern'], self.text,flags=obj['flags'])
                return match[0].strip()



if __name__ == '__main__':
    parser = Prescription_Parser('''Dr John Smith, M.D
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

Refill: 2 times''')
    print(parser.parse())
