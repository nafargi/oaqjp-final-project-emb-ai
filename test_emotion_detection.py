"""Unit tests for the EmotionDetection package (calls the live Watson service)."""
import unittest

from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Check the dominant emotion for one statement per emotion."""

    def check(self, text, expected):
        """Assert that the dominant emotion of text is the expected one."""
        self.assertEqual(emotion_detector(text)['dominant_emotion'], expected)

    def test_joy(self):
        """Joy statement."""
        self.check("I am glad this happened", "joy")

    def test_anger(self):
        """Anger statement."""
        self.check("I am really mad about this", "anger")

    def test_disgust(self):
        """Disgust statement."""
        self.check("I feel disgusted just hearing about this", "disgust")

    def test_sadness(self):
        """Sadness statement."""
        self.check("I am so sad about this", "sadness")

    def test_fear(self):
        """Fear statement."""
        self.check("I am really afraid that this will happen", "fear")


if __name__ == "__main__":
    unittest.main()
