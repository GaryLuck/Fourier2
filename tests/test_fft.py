import unittest
import cmath
import sys
import os

# Add parent directory to path so we can import fourier_demo
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from fourier_demo import fft
except ImportError:
    # Verify that fourier_demo is importable but fft might not be there yet
    import fourier_demo
    fft = None

class TestFFT(unittest.TestCase):
    def setUp(self):
        if fft is None:
            self.skipTest("fft function not yet implemented in fourier_demo")

    def assertComplexClose(self, a, b, rel_tol=1e-9, abs_tol=1e-9):
        self.assertTrue(cmath.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol),
                        f"{a} is not close to {b}")

    def test_fft_impulse(self):
        # Impulse: [1, 0, 0, 0]
        # FFT: [1, 1, 1, 1]
        data = [1.0, 0.0, 0.0, 0.0]
        expected = [complex(1, 0)] * 4
        result = fft(data)
        self.assertEqual(len(result), 4)
        for r, e in zip(result, expected):
            self.assertComplexClose(r, e)

    def test_fft_constant(self):
        # Constant: [1, 1, 1, 1]
        # FFT: [4, 0, 0, 0]
        data = [1.0, 1.0, 1.0, 1.0]
        expected = [complex(4, 0), complex(0, 0), complex(0, 0), complex(0, 0)]
        result = fft(data)
        self.assertEqual(len(result), 4)
        for r, e in zip(result, expected):
            self.assertComplexClose(r, e)

    def test_fft_alternating(self):
        # Alternating: [1, -1, 1, -1]
        # FFT: [0, 0, 4, 0] (Bin 2 is the Nyquist frequency)
        data = [1.0, -1.0, 1.0, -1.0]
        expected = [complex(0, 0), complex(0, 0), complex(4, 0), complex(0, 0)]
        result = fft(data)
        self.assertEqual(len(result), 4)
        for r, e in zip(result, expected):
            self.assertComplexClose(r, e)

if __name__ == '__main__':
    unittest.main()
