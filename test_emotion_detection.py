import json
import unittest
from emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    def test_emotion_detector(self):
        result_1 = emotion_detector("I am glad this happened")
        data_1 = json.loads(result_1) if isinstance(result_1, str) else result_1
        emotions_1 = data_1["emotionPredictions"][0]["emotion"] if "emotionPredictions" in data_1 else data_1
        self.assertEqual(max(emotions_1, key=emotions_1.get), "joy")

        result_2 = emotion_detector("I am really mad about this")
        data_2 = json.loads(result_2) if isinstance(result_2, str) else result_2
        emotions_2 = data_2["emotionPredictions"][0]["emotion"] if "emotionPredictions" in data_2 else data_2
        self.assertEqual(max(emotions_2, key=emotions_2.get), "anger")


if __name__ == "__main__":
    unittest.main()
