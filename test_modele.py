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

    def test_nightkeeper(self):
        m.clear()
        standing = np.asarray(m.actor("nightkeeper", .4)["eyes"])
        low = np.asarray(m.actor("nightkeeper", .4, mode="under")["eyes"])
        self.assertEqual(low.shape, (2, 3))
        self.assertTrue(np.all(standing[:, 1] > low[:, 1]))
        with m.group((1, 2, 3)):
            moved = m.actor("nightkeeper", .4, mode="under")["eyes"]
        np.testing.assert_allclose(moved, low + (1, 2, 3))
        with self.assertRaises(ValueError):
            m.actor("nightkeeper", 0, mode="unknown")

    def test_ceiling(self):
        heights = []
        for emerge, attack in ((0, 0), (1, 0), (1, 1)):
            m.clear()
            state = m.actor("ceiling", .4, emerge=emerge, jaw=.8, attack=attack)
            eyes = np.asarray(state["eyes"])
            self.assertEqual(eyes.shape, (2, 3))
            heights.append(eyes[:, 1].mean())
        self.assertGreater(heights[0], heights[1])
        self.assertGreater(heights[1], heights[2])
        with m.group((0, 5, 0)):
            moved = m.actor("ceiling", .4, emerge=1, jaw=.8, attack=1)
        np.testing.assert_allclose(moved["eyes"], eyes + (0, 5, 0))

    def test_room(self):
        m.clear()
        m.props.room(.4)
        m.actor("dog", .4, sit=1, pos=(1.04, .03, .87))
        m.actor("nightkeeper", .4, mode="under", pos=(.12, 0, -.32))
        frame = m.render(cam=(.2, 2.4, 6.8), target=(.2, 2.1, -1), w=240, h=144, night=.4)
        self.assertGreater(np.asarray(frame).std(), 10)

    def test_prop_controls(self):
        for shape, control in ((m.props.wardrobe, "opening"), (m.props.cake, "blow"),
                               (m.props.heart, "wings"), (m.props.bed, "blanket")):
            with self.subTest(control=control):
                frames = []
                for value in (0, 1):
                    m.clear()
                    shape(**{control: value})
                    frames.append(np.asarray(m.render(cam=(0, 2, 6), target=(0, 1.7, 0),
                                                      w=160, h=160, dof=0)))
                self.assertFalse(np.array_equal(*frames))

    def test_monster(self):
        m.clear()
        result = m.actor("monster", 1, knee=1, soft=.8, reach=.85, tear=.54)
        self.assertEqual(len(result["eyes"]), 2)
        self.assertEqual(len(result["wrist"]), 3)
        self.assertEqual(m.render(w=180).size, (180, 320))


if __name__ == "__main__":
    unittest.main()
