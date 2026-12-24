# Use from Python

<!-- agent-hint
covers: the detector class, its methods and how the ovos-plugin-manager factory creates it
source: ovos_lang_detector_fasttext_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: model.md
-->

This page tells you how to call the detector from your own code. You can create the class, or let `ovos-plugin-manager` create the detector that the configuration names.

## Through the factory

```python
from ovos_plugin_manager.language import OVOSLangDetectionFactory

detector = OVOSLangDetectionFactory.create(
    {"language": {"detection_module": "ovos-lang-detector-fasttext-plugin"}})
print(detector.detect("olá mundo"))
```

With no argument, `create` reads the `language` section of your configuration. The factory finds the plugin by its entry point, `ovos-lang-detector-fasttext-plugin`, in the group `opm.lang.detect`. The stable release registers the same name in the group `neon.plugin.lang.detect`, which `ovos-plugin-manager` also reads.

If the plugin fails to load, the factory can try another detector. Name it in `language.ovos-lang-detector-fasttext-plugin.fallback_module`. `ovos-plugin-manager` 2.2.0 tries it only when the `language` section also holds a block with the name of that detector.

## The class

`FastTextLangDetectPlugin` is in the module `ovos_lang_detector_fasttext_plugin`. It is a subclass of `LanguageDetector` from `ovos_plugin_manager.templates.language`. The constructor takes an optional `config` dictionary, and the plugin reads no key from it.

| Member | Returns |
| :--- | :--- |
| `detect(text)` | the tag of the language that the model ranks first |
| `detect_probs(text)` | a dictionary from tag to score, with at most five entries |
| `available_languages` | an empty set |

The score is the number that `fasttext` gives for the label. If two labels give the same tag, the dictionary holds one entry. That entry has the score of the label with the lower rank.

---
[← Prev](model.md) · [Home](index.md)
