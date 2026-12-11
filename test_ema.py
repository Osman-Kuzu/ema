import unittest
import ema as m

class T(unittest.TestCase):
    def test_flat(self):
        self.assertEqual(m.ema([1.0, 1.0, 1.0], 0.5), [1.0, 1.0, 1.0])

    def test_step(self):
        out = m.ema([0.0, 10.0], 0.5)
        self.assertAlmostEqual(out[1], 5.0)

    def test_alpha(self):
        with self.assertRaises(ValueError):
            m.ema([1.0], 0.0)


    def test_halflife(self):
        self.assertAlmostEqual(m.alpha_from_halflife(1), 0.5)

if __name__ == "__main__":
    unittest.main()
