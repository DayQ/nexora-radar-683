import unittest
from datetime import date
from intelligence import analyze
from monitor import extract
class Test(unittest.TestCase):
 def test_basic(self):
  x=analyze('Fecha límite: 08/12/2026. Precio referencial: Bs 12.000,50. No se requiere experiencia empresarial.', 'Cotización de switches',date(2026,11,27)); self.assertEqual(x['deadline'],'2026-12-08');self.assertEqual(x['amount'],'Bs 12.000,50');self.assertEqual(x['priority'],'Potencial alta')
 def test_unknown(self):
  x=analyze('Sin información','Compra de switches');self.assertIsNone(x['deadline']);self.assertEqual(x['experience'],'Pendiente de verificar')
 def test_expired(self):
  self.assertEqual(analyze('Presentación de propuestas: 1 de enero de 2025',today=date(2026,11,27))['priority'],'Vencida según fecha extraída')
 def test_extract(self):
  self.assertEqual(len(extract('<a href="/x">Adquisición de switches Cisco</a>','https://example.org/')),1)
if __name__=='__main__':unittest.main()
