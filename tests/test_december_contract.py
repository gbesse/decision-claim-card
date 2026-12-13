import unittest
from claim_card import card

class Contract(unittest.TestCase):
    def test_invalid_coverage_never_becomes_a_public_claim(self):
        for lang in ('fr','en','es'):
            for value in (True,1.2,float('nan')):
                with self.assertRaises(ValueError):
                    card({'hard':{'accuracy':0.5,'n_items':2,'coverage':value}},
                         'https://example.org/result','abc',lang)
        report=card({'hard':{'accuracy':0.5,'n_items':2,'coverage':0}},
                    'https://example.org/result','abc')
        self.assertIn('0.0%', report)
