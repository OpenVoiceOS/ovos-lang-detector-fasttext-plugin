import sys
from unittest.mock import MagicMock

sys.modules["fasttext"] = MagicMock()
sys.modules["huggingface_hub"] = MagicMock()

from ovos_lang_detector_fasttext_plugin import FastTextLangDetectPlugin


def test_model_labels_become_bcp47_tags():
    plugin = FastTextLangDetectPlugin()
    plugin.lid.predict.return_value = (["__label__por_Latn", "__label__zho_Hant"], [0.9, 0.1])
    assert plugin.detect("olá mundo") == "pt"
    assert plugin.detect_probs("olá mundo") == {"pt": 0.9, "zh-Hant": 0.1}
