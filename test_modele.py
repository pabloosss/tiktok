"""Podstawowe testy modeli i ich animacji. Wymagają zbudowanego renderera."""
import unittest
import numpy as np
from katalog import thumbnail
import modele as m


class TestModels(unittest.TestCase):
    def test_all_samples(self):
        for name in m.CHARACTERS + m.PROPS:
            with self.subTest(name=name):
                frame = thumbnail(name, 0.4, 144)
                self.assertEqual(frame.size, (144, 144))
                self.assertGreater(np.asarray(frame).std(), 10)

    def test_motion(self):
        for name in m.CHARACTERS:
            with self.subTest(name=name):
                a = np.asarray(thumbnail(name, .14, 128))
                b = np.asarray(thumbnail(name, .54, 128))
                self.assertFalse(np.array_equal(a, b))

    def test_attachment(self):
        m.clear()
        hands = m.actor("kuba", 0, left=m.props.shield)
        with m.group((3, 0, 0)):
            moved = m.actor("kuba", 0, left=m.props.shield)
        np.testing.assert_allclose(np.subtract(moved, hands), [[3, 0, 0], [3, 0, 0]])

    def test_monster(self):
        m.clear()
        result = m.actor("monster", 1, knee=1, soft=.8, reach=.85, tear=.54)
        self.assertEqual(len(result["eyes"]), 2)
        self.assertEqual(len(result["wrist"]), 3)
        self.assertEqual(m.render(w=180).size, (180, 320))


if __name__ == "__main__":
    unittest.main()
