# FastText Language Identification

<!-- agent-hint
covers: what the plugin does, how to install it, the mycroft.conf block and a Python example
source: ovos_lang_detector_fasttext_plugin/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin identifies the language of a text. It runs the [fasttext-language-identification](https://huggingface.co/facebook/fasttext-language-identification) model on your device. Meta released this model as part of the [NLLB](https://github.com/facebookresearch/fairseq/blob/nllb/README.md#lid-model) project.

## Install

```bash
uv pip install ovos-lang-detector-fasttext-plugin "numpy<2"
```

Run the command in the environment that runs OpenVoiceOS. Then restart OpenVoiceOS. The plugin needs these items:

- A C++ compiler. `fasttext` 0.9.3 has no wheel for Python 3.11 or later, so the installer compiles it.
- NumPy 1. With NumPy 2, `detect` and `detect_probs` raise `ValueError` ([issue #33](https://github.com/OpenVoiceOS/ovos-lang-detector-fasttext-plugin/issues/33)). NumPy 1 has no wheel for Python 3.13 or later, so use Python 3.11 or 3.12.
- Network access for the first load, which downloads the model.

The stable release needs a version of `ovos-plugin-manager` below 3. If your environment has `ovos-plugin-manager` 3, add `--prerelease=allow`. Only prereleases of this plugin accept version 3.

## Configuration

Select the plugin in `mycroft.conf`:

```json
{
  "language": {
    "detection_module": "ovos-lang-detector-fasttext-plugin"
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `language.detection_module` | `ovos-lang-detector-plugin-server` | names the language detector that `ovos-plugin-manager` loads |

The default comes from the `mycroft.conf` of [ovos-config](https://github.com/OpenVoiceOS/ovos-config). The plugin reads no key of its own.

## Example

```python
from ovos_lang_detector_fasttext_plugin import FastTextLangDetectPlugin

clf = FastTextLangDetectPlugin()
print(clf.detect("olá mundo"))
print(clf.detect_probs("olá mundo"))
```

`detect` returns one language tag. `detect_probs` returns at most five tags, each with its score.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [The model and the language tags](docs/model.md) | the model download, the form of the tags and the limits |
| [Use from Python](docs/python.md) | the class, its methods and the factory of `ovos-plugin-manager` |
| [OVOS technical manual: language detection and translation](https://openvoiceos.github.io/beta-technical-manual/translation-plugins/) | the other detection and translation plugins, and how to choose one |

## Related projects

- [ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager) defines the `LanguageDetector` template that this plugin implements.
- [fairseq](https://github.com/facebookresearch/fairseq/blob/nllb/README.md#lid-model) holds the NLLB project, the source of the language identification model.

## License

The plugin code has the [Apache License 2.0](LICENSE). The model is a separate download with the non-commercial license CC BY-NC 4.0, as its [model card](https://huggingface.co/facebook/fasttext-language-identification) states.
