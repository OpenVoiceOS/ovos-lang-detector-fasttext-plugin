# The model and the language tags

<!-- agent-hint
covers: the model download, the form of the language tags and the limits of the detector
source: ovos_lang_detector_fasttext_plugin/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: python.md
-->

This page tells you where the model comes from and what the detector returns. Read it before you install the plugin on a device with no network.

## The model

The plugin uses one model, and no configuration key changes it.

| Item | Value |
| :--- | :--- |
| Hugging Face repository | `facebook/fasttext-language-identification` |
| File | `model.bin` |

The plugin calls `hf_hub_download` for this file when it creates a detector. Then `fasttext` loads the file. `huggingface_hub` keeps the file in the Hugging Face cache of the user that runs the process.

The first load needs network access. For a device with no network, load the plugin once while the device is online, as the same user.

The model has the non-commercial license CC BY-NC 4.0, as its [model card](https://huggingface.co/facebook/fasttext-language-identification) states.

## From a text to a tag

```mermaid
flowchart LR
    A[text] --> B[fasttext model]
    B --> C["label with the __label__ prefix"]
    C --> D[remove the prefix]
    D --> E["langcodes.standardize_tag"]
    E --> F[language tag]
```

Each label of the model joins a language code and a script code, for example `__label__spa_Latn`. The plugin removes the `__label__` prefix and gives the rest to `standardize_tag` of `langcodes`. The result is the language tag: `spa_Latn` becomes `es`, and `arb_Arab` becomes `arb-Arab`.

## Languages

The model sets which languages the detector can name. The plugin holds no list: `available_languages` returns an empty set. The [model card](https://huggingface.co/facebook/fasttext-language-identification) describes the languages.

## Limits

- With NumPy 2, `detect` and `detect_probs` raise `ValueError` ([issue #33](https://github.com/OpenVoiceOS/ovos-lang-detector-fasttext-plugin/issues/33)). Install `"numpy<2"` beside the plugin.
- The NLLB translation plugin refuses some tags of this detector, for example `arb-Arab` ([ovos-translate-plugin-nllb issue #24](https://github.com/OpenVoiceOS/ovos-translate-plugin-nllb/issues/24)).

---
[Home](index.md) · [Next →](python.md)
