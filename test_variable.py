import unittest
from tablero import Variable, Tablero

class TestVariable(unittest.TestCase):
    def test_casilla_fija(self):
        v = Variable(0, 0, '5')
        self.assertTrue(v.fixed)
        self.assertEqual(v.domain, {'5'})
        self.assertTrue(v.is_assigned())
        self.assertEqual(v.assigned, '5')
        self.assertFalse(v.assign('7'))  # no debe permitir cambiar

    def test_casilla_vacia(self):
        v = Variable(0, 1, '0')
        self.assertFalse(v.fixed)
        self.assertEqual(v.domain, set(str(i) for i in range(1, 10)))
        self.assertFalse(v.is_assigned())
        self.assertIsNone(v.assigned)

    def test_asignar_y_desasignar(self):
        v = Variable(0, 2, '0')
        ok = v.assign('7')
        self.assertTrue(ok)
        self.assertTrue(v.is_assigned())
        self.assertEqual(v.domain, {'7'})
        self.assertEqual(v.assigned, '7')
        v.unassign(set(str(i) for i in range(1, 10)))
        self.assertFalse(v.is_assigned())
        self.assertEqual(v.domain, set(str(i) for i in range(1, 10)))

    def test_poda_y_restauracion(self):
        v = Variable(1, 1, '0')
        self.assertIn('3', v.domain)
        v.remove_from_domain('3', 'test')
        self.assertNotIn('3', v.domain)
        v.restore_prunings('test')
        self.assertIn('3', v.domain)

    def test_integracion_con_tablero(self):
        t = Tablero('m1.txt')
        valor = t.getCelda(0, 0)
        v = Variable(0, 0, valor)
        if valor != '0':
            self.assertTrue(v.fixed)
            self.assertEqual(v.domain, {valor})
            self.assertEqual(v.assigned, valor)
        else:
            self.assertFalse(v.fixed)
            self.assertEqual(v.domain, set(str(i) for i in range(1, 10)))
            self.assertIsNone(v.assigned)

if __name__ == "__main__":
    unittest.main()
