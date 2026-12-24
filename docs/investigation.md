# Technical investigation

Observed on December 24, 2026, POCO F7 Ultra, Global HyperOS 4.0.3.0.XOMMIXM.D02, Android 17. AI Service 4.2.16_bbd2969_261028_exp. No root.

## Evidence

Base directory: /storage/emulated/0/Android/data/com.xiaomi.aiservice/files/download/taiyi

| Relative directory | Files | Bytes per file | Redundant copies |
|---|---:|---:|---:|
| model/ai_search_model_qnn_8750/2 | 66 | 497365615 | 65 |
| model/tag_model_dlc/1 | 69 | 35165056 | 68 |
| model/ocr_plus_qnn_minn_oversea/1 | 71 | 15886812 | 70 |
| plugin/ocr_plus_qnn_oversea/2 | 71 | 22412869 | 70 |

All files within each group shared the corresponding SHA-256 digest:

- AI Search v2: `d710df1f48f7cb8ad40a15e72f1ff6f521c77ec3610ba32302aceae4cd49468e`
- Tag: `9a3788a82e71851c5ba6883f929596830392970a56487a4191939e3059e26363`
- OCR model: `eb09bad87d4adc161ab95a1cd0f1c88d46fb258b97d2578146e162de5a65be1c`
- OCR plugin: `7231e73052e73ef07a3116227904783620123f25cd35743b617ce08caac171f2`

AI Search v5 was distinct (497367966 bytes, SHA-256 `a4bd1c418140b89133beb8e310b564d7dc72fafb3ec61d0fe109c98afc00ea1e`) and preserved.

## Read-only diagnostics

With authorized ADB shell access:

```sh
adb shell 'du -k -d 3 /sdcard/Android/data/com.xiaomi.aiservice/files/download/taiyi | sort -nr'
adb shell 'cd /sdcard/Android/data/com.xiaomi.aiservice/files/download/taiyi/model/ai_search_model_qnn_8750/2 && sha256sum *.model'
```

Access may differ across Android versions. Hashing large files can take time and consume battery.

## Cleanup experiment

The canonical v2 file and distinct v5 model were preserved. One verified duplicate was removed first, then six batches of ten and a final batch of four. Original and candidate hashes were checked before deletion, and originals checked afterward. Gallery license plate search returned eight results throughout. No new relevant errors were observed in the monitored logs. Pre-existing configuration errors remained.

65 removed files account for 32,328,764,975 bytes. The other 208 redundant copies were left untouched.

## Limitations

This is one tested device. OCR functionality, complete reindexing, reboot behavior and long-term recurrence were not verified. Matching hashes establish identical bytes, not whether an application requires a particular path. Repeated downloads are a hypothesis, not a confirmed root cause on this device. No blanket deletion command is provided.
